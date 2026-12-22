#!/usr/bin/env python3
# T++ Tier 2 Phase B1: operator overloading machinery + expression hooks
src = open('t++gen.c').read()

# ===================== helper block after tpp_ovl_finish =====================
old = """/* the zero-argument constructor of a class, or NULL */
static Sym *tpp_default_ctor(Sym *cls)
{"""
assert src.count(old) == 1
src = src.replace(old, """/* ---------------- operator overloading (T++ Tier 2) ---------------- */
static int tpp_op_tok(const char *s)
{
    return tok_alloc(s, strlen(s))->tok;
}

/* map an operator token to its "operator..." name token */
static int tpp_op_name_tok(int op)
{
    char buf[32];
    const char *n = NULL;
    switch (op) {
    case '+': n = "operator+"; break;
    case '-': n = "operator-"; break;
    case '*': n = "operator*"; break;
    case '/': n = "operator/"; break;
    case '%': n = "operator%"; break;
    case '&': n = "operator&"; break;
    case '|': n = "operator|"; break;
    case '^': n = "operator^"; break;
    case '~': n = "operator~"; break;
    case '!': n = "operator!"; break;
    case '<': n = "operator<"; break;
    case '>': n = "operator>"; break;
    case '=': n = "operator="; break;
    case TOK_SHL: n = "operator<<"; break;
    case TOK_SHR: n = "operator>>"; break;
    case TOK_EQ: n = "operator=="; break;
    case TOK_NE: n = "operator!="; break;
    case TOK_LE: n = "operator<="; break;
    case TOK_GE: n = "operator>="; break;
    case TOK_INC: n = "operator++"; break;
    case TOK_DEC: n = "operator--"; break;
    default:
        if (op >= TOK_A_MOD && op <= TOK_A_DIV) {
            /* compound assignment: name = base op + '=' */
            const char *b = NULL;
            switch (op & 0x7f) {
            case '+': b = "+"; break;
            case '-': b = "-"; break;
            case '*': b = "*"; break;
            case '/': b = "/"; break;
            case '%': b = "%"; break;
            }
            if (b) {
                snprintf(buf, sizeof buf, "operator%s=", b);
                n = buf;
            }
        } else if (op == TOK_A_XOR) n = "operator^=";
        else if (op == TOK_A_OR) n = "operator|=";
        else if (op == TOK_A_SHL) n = "operator<<=";
        else if (op == TOK_A_SAR) n = "operator>>=";
        break;
    }
    return n ? tpp_op_tok(n) : 0;
}

/* class sym of a struct-typed SValue type, or NULL */
static Sym *tpp_cls_of(CType *t)
{
    if ((t->t & VT_BTYPE) == VT_STRUCT && t->ref &&
        tpp_class_find(t->ref))
        return t->ref;
    return NULL;
}

/* ADL-ish free operator lookup: plain name, then namespace of each class */
static TppOvl *tpp_free_op_find(int ntok, Sym *lc, Sym *rc)
{
    TppOvl *ov = tpp_ovl_find(NULL, ntok);
    int i;
    if (ov && ov->nb)
        return ov;
    for (i = 0; i < 2; i++) {
        Sym *c = i ? rc : lc;
        if (c) {
            const char *nm = get_tok_str(c->v & ~(SYM_FIELD | SYM_STRUCT), NULL);
            const char *p = strstr(nm, "::");
            if (p) {
                char buf[256];
                TppNs *ns;
                snprintf(buf, sizeof buf, "%.*s", (int)(p - nm), nm);
                ns = tpp_ns_by_name(tok_alloc(buf, strlen(buf))->tok);
                if (ns) {
                    int key = tpp_ns_key_in(ns, ntok);
                    ov = tpp_ovl_find(NULL, key);
                    if (ov && ov->nb)
                        return ov;
                }
            }
        }
    }
    return NULL;
}

/* call with the fn slot + extras + real args already on the vstack:
   [fn][nb_extra entries][nreal args].  Resolves *ov when given. */
static void tpp_pre_call(TppOvl *ov, int nreal, int nb_extra, const char *ctx)
{
    Sym *fn;
    int nb = nreal + nb_extra;
    SValue ret;
    int ret_nregs = 0, ret_align = 0, regsize = 0, sret_slot = 0;
    CType ftype;
    if (ov && ov->nb >= 2) {
        fn = tpp_ovl_finish(ov, nreal, &nb, ctx);
    } else if (ov && ov->nb == 1) {
        fn = ov->fns[0];
        {
            /* rewrite the fn slot and convert the real args */
            SValue *fs = vtop - nb;
            Sym *sa = fn->type.ref->next;
            int i;
            if (sa && (sa->v & ~SYM_FIELD) == tpp_get_this_tok())
                sa = sa->next;
            fs->sym = fn;
            fs->type = fn->type;
            fs->r = fn->r;
            fs->r2 = VT_CONST;
            fs->c.i = 0;
            for (i = 0; i < nreal; i++) {
                SValue *save = vtop;
                vtop = &vtop[nreal - nb - i]; /* arg i from the bottom of the args */
                gfunc_param_typed(fn->type.ref, sa);
                vtop = save;
                if (sa)
                    sa = sa->next;
            }
            if (sa) {
                nb = tpp_fill_defaults(fn->type.ref, sa, nb);
                while (sa && tpp_def_get(sa))
                    sa = sa->next;
            }
            if (sa)
                tpp_error("too few arguments to %s", ctx);
        }
    } else {
        fn = (vtop - nb)->sym;
    }
    ftype = fn->type.ref->type; /* return type */
    if ((ftype.t & VT_BTYPE) == VT_STRUCT) {
        int variadic = (fn->type.ref->sc.f.func_type == FUNC_ELLIPSIS);
        ret_nregs = gfunc_sret(&ftype, variadic, &ret.type, &ret_align, &regsize);
        if (!ret_nregs) {
            int size, align;
            size = type_size(&ftype, &align);
            loc = (loc - size) & -align;
            sret_slot = loc;
            ret.type = ftype;
            ret.r = VT_LOCAL | VT_LVAL;
            ret.c.i = sret_slot;
            /* insert the hidden return slot just above the fn slot */
            vseti(VT_LOCAL, sret_slot);
            {
                SValue tmp = *vtop;
                SValue *p = vtop - nb;
                memmove(p + 1, p, nb * sizeof(SValue));
                *p = tmp;
            }
            nb++;
        } else {
            ret.type = ftype;
        }
    } else {
        ret_nregs = 0;
        ret.type = ftype;
    }
    gfunc_call(nb);
    if ((ftype.t & VT_BTYPE) == VT_STRUCT) {
        if (ret_nregs) {
            /* register return: assemble into a stack slot (like the C path) */
            int r, size, align, addr, offset;
            for (r = ret.r + ret_nregs; r-- > ret.r;) {
                vsetc(&ret.type, r, &ret.c);
                vtop->r2 = ret.r2;
            }
            size = type_size(&ftype, &align);
            if (regsize > align)
                align = regsize;
            loc = (loc - size) & -align;
            addr = loc;
            offset = 0;
            for (;;) {
                vset(&ret.type, VT_LOCAL | VT_LVAL, addr + offset);
                vswap();
                vstore();
                vtop--;
                if (--ret_nregs == 0)
                    break;
                offset += regsize;
            }
            vset(&ftype, VT_LOCAL | VT_LVAL, addr);
        } else {
            vset(&ftype, VT_LOCAL | VT_LVAL, sret_slot);
        }
    } else {
        ret.r2 = VT_CONST;
        ret.r = is_float(ret.type.t) ? reg_fret(ret.type.t) : REG_IRET;
        ret.c.i = 0;
        vsetc(&ret.type, ret.r, &ret.c);
        vtop->r2 = ret.r2;
        if (ret.type.t & VT_REFERENCE) {
            vtop->type.t &= ~VT_REFERENCE;
            indir();
        }
    }
}

/* push the object address of the value on top (lvalue or rvalue) */
static void tpp_addr_of_top(void)
{
    if (vtop->r & VT_LVAL) {
        gaddrof();
        vtop->type = char_pointer_type;
    } else {
        /* rvalue: already a value in a register -- keep as pointer */
        vtop->type = char_pointer_type;
    }
}

/* binary operator desugar: stack has [lhs][rhs]; returns 1 if handled */
static int tpp_try_binop(int op)
{
    Sym *lc, *rc, *m;
    TppOvl *ov;
    int ntok;
    SValue rhs, lhs;
    if (tpp_state->filetype != AFF_TYPE_CXX)
        return 0;
    lc = tpp_cls_of(&vtop[-1].type);
    rc = tpp_cls_of(&vtop->type);
    if (!lc && !rc)
        return 0;
    ntok = tpp_op_name_tok(op);
    if (!ntok)
        return 0;
    if (lc && (m = tpp_find_method2(lc, ntok, NULL)) != NULL) {
        rhs = *vtop; vpop();
        lhs = *vtop; vpop();
        vset(&m->type, m->r, m->sc.c);
        vtop->sym = m;
        if (m->r & VT_SYM)
            vtop->c.i = 0;
        vsetc(&lhs.type, lhs.r, &lhs.c);
        vtop->sym = lhs.sym;
        vtop->r2 = lhs.r2;
        tpp_addr_of_top();
        vsetc(&rhs.type, rhs.r, &rhs.c);
        vtop->sym = rhs.sym;
        vtop->r2 = rhs.r2;
        tpp_pre_call(tpp_ovl_by_member(m), 1, 1, get_tok_str(ntok, NULL));
        return 1;
    }
    ov = tpp_free_op_find(ntok, lc, rc);
    if (ov && ov->nb) {
        rhs = *vtop; vpop();
        lhs = *vtop; vpop();
        vset(&ov->fns[0]->type, ov->fns[0]->r, ov->fns[0]->sc.c);
        vtop->sym = ov->fns[0];
        if (ov->fns[0]->r & VT_SYM)
            vtop->c.i = 0;
        vsetc(&lhs.type, lhs.r, &lhs.c);
        vtop->sym = lhs.sym;
        vtop->r2 = lhs.r2;
        vsetc(&rhs.type, rhs.r, &rhs.c);
        vtop->sym = rhs.sym;
        vtop->r2 = rhs.r2;
        tpp_pre_call(ov, 2, 0, get_tok_str(ntok, NULL));
        return 1;
    }
    return 0;
}

/* unary operator desugar: stack has [operand]; dummy=1 adds a trailing 0
   argument (postfix ++/--).  Returns 1 if handled. */
static int tpp_try_unaryop(int op, int dummy)
{
    Sym *c, *m;
    TppOvl *ov;
    int ntok;
    SValue lhs;
    if (tpp_state->filetype != AFF_TYPE_CXX)
        return 0;
    c = tpp_cls_of(&vtop->type);
    if (!c)
        return 0;
    ntok = tpp_op_name_tok(op);
    if (!ntok)
        return 0;
    if ((m = tpp_find_method2(c, ntok, NULL)) != NULL) {
        lhs = *vtop; vpop();
        vset(&m->type, m->r, m->sc.c);
        vtop->sym = m;
        if (m->r & VT_SYM)
            vtop->c.i = 0;
        vsetc(&lhs.type, lhs.r, &lhs.c);
        vtop->sym = lhs.sym;
        vtop->r2 = lhs.r2;
        tpp_addr_of_top();
        if (dummy)
            vpushi(0);
        tpp_pre_call(tpp_ovl_by_member(m), dummy, 1,
                     get_tok_str(ntok, NULL));
        return 1;
    }
    ov = tpp_free_op_find(ntok, c, NULL);
    if (ov && ov->nb) {
        lhs = *vtop; vpop();
        vset(&ov->fns[0]->type, ov->fns[0]->r, ov->fns[0]->sc.c);
        vtop->sym = ov->fns[0];
        if (ov->fns[0]->r & VT_SYM)
            vtop->c.i = 0;
        vsetc(&lhs.type, lhs.r, &lhs.c);
        vtop->sym = lhs.sym;
        vtop->r2 = lhs.r2;
        if (dummy)
            vpushi(0);
        tpp_pre_call(ov, 1 + dummy, 0, get_tok_str(ntok, NULL));
        return 1;
    }
    return 0;
}

/* compound assignment `a op= b` (operator+= ...); stack has [lhs];
   the rhs tokens are consumed here.  Returns 1 if handled. */
static int tpp_try_compound(int t)
{
    Sym *c, *m;
    TppOvl *ov;
    int ntok;
    SValue lhs, rhs;
    if (tpp_state->filetype != AFF_TYPE_CXX)
        return 0;
    c = tpp_cls_of(&vtop->type);
    if (!c)
        return 0;
    ntok = tpp_op_name_tok(t);
    if (!ntok)
        return 0;
    if ((m = tpp_find_method2(c, ntok, NULL)) != NULL) {
        lhs = *vtop; vpop();
        expr_eq();
        rhs = *vtop; vpop();
        vset(&m->type, m->r, m->sc.c);
        vtop->sym = m;
        if (m->r & VT_SYM)
            vtop->c.i = 0;
        vsetc(&lhs.type, lhs.r, &lhs.c);
        vtop->sym = lhs.sym;
        vtop->r2 = lhs.r2;
        tpp_addr_of_top();
        vsetc(&rhs.type, rhs.r, &rhs.c);
        vtop->sym = rhs.sym;
        vtop->r2 = rhs.r2;
        tpp_pre_call(tpp_ovl_by_member(m), 1, 1, get_tok_str(ntok, NULL));
        vpop(); /* discard the call result */
        vsetc(&lhs.type, lhs.r, &lhs.c);
        vtop->sym = lhs.sym;
        vtop->r2 = lhs.r2;
        return 1;
    }
    ov = tpp_free_op_find(ntok, c, NULL);
    if (ov && ov->nb) {
        lhs = *vtop; vpop();
        expr_eq();
        rhs = *vtop; vpop();
        vset(&ov->fns[0]->type, ov->fns[0]->r, ov->fns[0]->sc.c);
        vtop->sym = ov->fns[0];
        if (ov->fns[0]->r & VT_SYM)
            vtop->c.i = 0;
        vsetc(&lhs.type, lhs.r, &lhs.c);
        vtop->sym = lhs.sym;
        vtop->r2 = lhs.r2;
        vsetc(&rhs.type, rhs.r, &rhs.c);
        vtop->sym = rhs.sym;
        vtop->r2 = rhs.r2;
        tpp_pre_call(ov, 2, 0, get_tok_str(ntok, NULL));
        vpop();
        vsetc(&lhs.type, lhs.r, &lhs.c);
        vtop->sym = lhs.sym;
        vtop->r2 = lhs.r2;
        return 1;
    }
    return 0;
}

/* copy assignment `a = b`; stack has [lhs][rhs].  Returns 1 if a
   user-defined operator= was called (the result is the lhs). */
static int tpp_try_assign(void)
{
    Sym *c, *m;
    TppOvl *ov;
    int ntok;
    SValue lhs, rhs;
    if (tpp_state->filetype != AFF_TYPE_CXX)
        return 0;
    c = tpp_cls_of(&vtop[-1].type);
    if (!c)
        return 0;
    ntok = tpp_op_name_tok('=');
    if ((m = tpp_find_method2(c, ntok, NULL)) == NULL) {
        ov = tpp_free_op_find(ntok, c, tpp_cls_of(&vtop->type));
        if (ov && ov->nb) {
            rhs = *vtop; vpop();
            lhs = *vtop; vpop();
            vset(&ov->fns[0]->type, ov->fns[0]->r, ov->fns[0]->sc.c);
            vtop->sym = ov->fns[0];
            if (ov->fns[0]->r & VT_SYM)
                vtop->c.i = 0;
            vsetc(&lhs.type, lhs.r, &lhs.c);
            vtop->sym = lhs.sym;
            vtop->r2 = lhs.r2;
            vsetc(&rhs.type, rhs.r, &rhs.c);
            vtop->sym = rhs.sym;
            vtop->r2 = rhs.r2;
            tpp_pre_call(ov, 2, 0, "operator=");
            vpop();
            vsetc(&lhs.type, lhs.r, &lhs.c);
            vtop->sym = lhs.sym;
            vtop->r2 = lhs.r2;
            return 1;
        }
        return 0;
    }
    rhs = *vtop; vpop();
    lhs = *vtop; vpop();
    vset(&m->type, m->r, m->sc.c);
    vtop->sym = m;
    if (m->r & VT_SYM)
        vtop->c.i = 0;
    vsetc(&lhs.type, lhs.r, &lhs.c);
    vtop->sym = lhs.sym;
    vtop->r2 = lhs.r2;
    tpp_addr_of_top();
    vsetc(&rhs.type, rhs.r, &rhs.c);
    vtop->sym = rhs.sym;
    vtop->r2 = rhs.r2;
    tpp_pre_call(tpp_ovl_by_member(m), 1, 1, "operator=");
    vpop();
    vsetc(&lhs.type, lhs.r, &lhs.c);
    vtop->sym = lhs.sym;
    vtop->r2 = lhs.r2;
    return 1;
}

/* subscript / call: stack has [obj] or [fn-slot][obj][args]; used via
   tpp_try_binop-style helpers below */
static int tpp_try_subscript(void)
{
    Sym *c, *m;
    TppOvl *ov;
    SValue obj, idx;
    if (tpp_state->filetype != AFF_TYPE_CXX)
        return 0;
    c = tpp_cls_of(&vtop->type);
    if (!c)
        return 0;
    m = tpp_find_method2(c, tpp_op_tok("operator[]"), NULL);
    if (!m) {
        ov = tpp_free_op_find(tpp_op_tok("operator[]"), c, NULL);
        if (ov && ov->nb) {
            /* free operator[](obj, idx) -- parse the index first */
            obj = *vtop; vpop();
            next(); /* '[' */
            gexpr();
            idx = *vtop; vpop();
            skip(']');
            vset(&ov->fns[0]->type, ov->fns[0]->r, ov->fns[0]->sc.c);
            vtop->sym = ov->fns[0];
            if (ov->fns[0]->r & VT_SYM)
                vtop->c.i = 0;
            vsetc(&obj.type, obj.r, &obj.c);
            vtop->sym = obj.sym;
            vtop->r2 = obj.r2;
            vsetc(&idx.type, idx.r, &idx.c);
            vtop->sym = idx.sym;
            vtop->r2 = idx.r2;
            tpp_pre_call(ov, 2, 0, "operator[]");
            return 1;
        }
        return 0;
    }
    obj = *vtop; vpop();
    next(); /* '[' */
    gexpr();
    idx = *vtop; vpop();
    skip(']');
    vset(&m->type, m->r, m->sc.c);
    vtop->sym = m;
    if (m->r & VT_SYM)
        vtop->c.i = 0;
    vsetc(&obj.type, obj.r, &obj.c);
    vtop->sym = obj.sym;
    vtop->r2 = obj.r2;
    tpp_addr_of_top();
    vsetc(&idx.type, idx.r, &idx.c);
    vtop->sym = idx.sym;
    vtop->r2 = idx.r2;
    tpp_pre_call(tpp_ovl_by_member(m), 1, 1, "operator[]");
    return 1;
}

static int tpp_try_fncall(void)  /* operator()(args...) on a class object */
{
    Sym *c, *m;
    SValue obj;
    int nreal = 0;
    TppOvl *ov;
    if (tpp_state->filetype != AFF_TYPE_CXX)
        return 0;
    c = tpp_cls_of(&vtop->type);
    if (!c)
        return 0;
    m = tpp_find_method2(c, tpp_op_tok("operator()"), NULL);
    if (!m) {
        ov = tpp_free_op_find(tpp_op_tok("operator()"), c, NULL);
        if (!ov || !ov->nb)
            return 0;
        obj = *vtop; vpop();
        next(); /* '(' */
        {
            /* [fn][obj][args...] */
            int nargs = 0;
            vset(&ov->fns[0]->type, ov->fns[0]->r, ov->fns[0]->sc.c);
            vtop->sym = ov->fns[0];
            if (ov->fns[0]->r & VT_SYM)
                vtop->c.i = 0;
            vsetc(&obj.type, obj.r, &obj.c);
            vtop->sym = obj.sym;
            vtop->r2 = obj.r2;
            if (tok != ')') {
                for (;;) {
                    expr_eq();
                    nargs++;
                    if (tok == ')')
                        break;
                    skip(',');
                }
            }
            skip(')');
            tpp_pre_call(ov, 1 + nargs, 0, "operator()");
        }
        return 1;
    }
    obj = *vtop; vpop();
    next(); /* '(' */
    vset(&m->type, m->r, m->sc.c);
    vtop->sym = m;
    if (m->r & VT_SYM)
        vtop->c.i = 0;
    vsetc(&obj.type, obj.r, &obj.c);
    vtop->sym = obj.sym;
    vtop->r2 = obj.r2;
    tpp_addr_of_top();
    if (tok != ')') {
        for (;;) {
            expr_eq();
            nreal++;
            if (tok == ')')
                break;
            skip(',');
        }
    }
    skip(')');
    tpp_pre_call(tpp_ovl_by_member(m), nreal, 1, "operator()");
    return 1;
}

/* the zero-argument constructor of a class, or NULL */
static Sym *tpp_default_ctor(Sym *cls)
{""")

# ===================== forward declarations =====================
old = """ST_FUNC void gen_op(int op)
{
    int u, t1, t2, bt1, bt2, t;"""
assert src.count(old) == 1
src = src.replace(old, """static int tpp_try_binop(int op);
static int tpp_try_unaryop(int op, int dummy);
static int tpp_try_assign(void);
static int tpp_try_compound(int t);
static int tpp_try_subscript(void);
static int tpp_try_fncall(void);

ST_FUNC void gen_op(int op)
{
    int u, t1, t2, bt1, bt2, t;""")

# ===================== gen_op hook =====================
old = """    if (bt1 == VT_STRUCT || bt2 == VT_STRUCT) {
        tpp_error("operation on a struct");
    } else if (bt1 == VT_FUNC || bt2 == VT_FUNC) {"""
assert src.count(old) == 1
src = src.replace(old, """    if (bt1 == VT_STRUCT || bt2 == VT_STRUCT) {
        if (tpp_try_binop(op))
            return;
        tpp_error("operation on a struct");
    } else if (bt1 == VT_FUNC || bt2 == VT_FUNC) {""")

# ===================== unary '-' hook =====================
old = """    case '-':
        next();
        unary();
        t = vtop->type.t & VT_BTYPE;
\tif (is_float(t)) {"""
assert src.count(old) == 1
src = src.replace(old, """    case '-':
        next();
        unary();
        if (tpp_try_unaryop('-', 0))
            break;
        t = vtop->type.t & VT_BTYPE;
\tif (is_float(t)) {""")

# ===================== unary '!' hook =====================
old = """    case '!':
        next();
        unary();
        if ((vtop->r & (VT_VALMASK | VT_LVAL | VT_SYM)) == VT_CONST) {"""
assert src.count(old) == 1
src = src.replace(old, """    case '!':
        next();
        unary();
        if (tpp_try_unaryop('!', 0))
            break;
        if ((vtop->r & (VT_VALMASK | VT_LVAL | VT_SYM)) == VT_CONST) {""")

# ===================== unary '~' hook =====================
old = """    case '~':
        next();
        unary();
        vpushi(-1);
        gen_op('^');
        break;"""
assert src.count(old) == 1
src = src.replace(old, """    case '~':
        next();
        unary();
        if (tpp_try_unaryop('~', 0))
            break;
        vpushi(-1);
        gen_op('^');
        break;""")

# ===================== prefix ++/-- hook =====================
old = """    case TOK_INC:
    case TOK_DEC:
        t = tok;
        next();
        unary();
        inc(0, t);
        break;"""
assert src.count(old) == 1
src = src.replace(old, """    case TOK_INC:
    case TOK_DEC:
        t = tok;
        next();
        unary();
        if (tpp_try_unaryop(t, 0))
            break;
        inc(0, t);
        break;""")

# ===================== postfix ++/-- hook =====================
old = """            inc(1, tok);"""
assert src.count(old) == 1
src = src.replace(old, """            if (!tpp_try_unaryop(tok, 1))
                inc(1, tok);""")

# ===================== postfix '[' hook =====================
old = """        } else if (tok == '[') {
            next();
            gexpr();
            gen_op('+');
            indir();
            skip(']');
        } else if (tok == '(') {"""
assert src.count(old) == 1
src = src.replace(old, """        } else if (tok == '[') {
            if (tpp_try_subscript())
                continue;
            next();
            gexpr();
            gen_op('+');
            indir();
            skip(']');
        } else if (tok == '(') {
            if ((vtop->type.t & VT_BTYPE) == VT_STRUCT && tpp_try_fncall())
                continue;""")

# ===================== expr_eq assignment/compound hooks =====================
old = """        test_lvalue();
        t = tok;
        next();
        if (t == '=') {
            expr_eq();
        } else {
            vdup();
            expr_eq();
            gen_op(t & 0x7f);
        }
        vstore();"""
assert src.count(old) == 1
src = src.replace(old, """        test_lvalue();
        t = tok;
        next();
        if (t == '=') {
            expr_eq();
            if (tpp_try_assign())
                return;
        } else {
            if (tpp_try_compound(t))
                return;
            vdup();
            expr_eq();
            gen_op(t & 0x7f);
        }
        vstore();""")

open('t++gen.c','w').write(src)
print("PATCH T2-B1 applied")
