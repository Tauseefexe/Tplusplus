#!/usr/bin/env python3
# T++ Tier 2 Phase B2: operator names in declarators, class temporaries,
# and struct returns in method calls.
src = open('tccgen.c').read()

# ---- operator-name parser (after tpp_op_name_tok) ----
old = """/* class sym of a struct-typed SValue type, or NULL */
static Sym *tpp_cls_of(CType *t)
{"""
assert src.count(old) == 1
src = src.replace(old, """/* parse `operator OP` at a declarator-name site */
static int tpp_parse_operator_name(void)
{
    int t = tok, ntok;
    switch (t) {
    case TOK_INC:
        next();
        return tpp_op_tok("operator++");
    case TOK_DEC:
        next();
        return tpp_op_tok("operator--");
    case '(':
        next();
        skip(')');
        return tpp_op_tok("operator()");
    case '[':
        next();
        skip(']');
        return tpp_op_tok("operator[]");
    case TOK_ARROW:
        next();
        return tpp_op_tok("operator->");
    case '-':
        next();
        if (tok == '>') {
            next();
            return tpp_op_tok("operator->");
        }
        return tpp_op_tok("operator-");
    default:
        ntok = tpp_op_name_tok(t);
        if (!ntok)
            tcc_error("invalid operator '%s'", get_tok_str(t, NULL));
        next();
        return ntok;
    }
}

/* class sym of a struct-typed SValue type, or NULL */
static Sym *tpp_cls_of(CType *t)
{""")

# ---- declarator-name hook ----
old = """    } else if (tok >= TOK_IDENT && (td & TYPE_DIRECT)) {
\t/* type identifier */
\t*v = tok;
\tnext();"""
assert src.count(old) == 1
src = src.replace(old, """    } else if (tok == TOK_OPERATOR && (td & TYPE_DIRECT)) {
\t/* T++: operator name */
\tnext();
\t*v = tpp_parse_operator_name();
    } else if (tok >= TOK_IDENT && (td & TYPE_DIRECT)) {
\t/* type identifier */
\t*v = tok;
\tnext();""")

# ---- class temporary helper (before tpp_default_ctor's use in unary) ----
old = """/* the zero-argument constructor of a class, or NULL */
static Sym *tpp_default_ctor(Sym *cls)
{"""
assert src.count(old) == 1
src = src.replace(old, """/* build a class temporary `S(...)` / `S()`: tok == '(' */
static void tpp_temporary(Sym *cls)
{
    CType ot = cls->type;
    int size, align, addr;
    TppOvl *ov;
    if ((ot.t & VT_BTYPE) != VT_STRUCT) {
        ot.t = VT_STRUCT;
        ot.ref = cls;
    }
    size = type_size(&ot, &align);
    if (size < 0)
        tcc_error("incomplete type in temporary");
    loc = (loc - size) & -align;
    addr = loc;
    ov = tpp_ovl_find(cls, 0);
    if (ov && ov->nb) {
        int nreal = 0;
        Sym *m = ov->fns[0];
        next(); /* '(' */
        vset(&m->type, m->r, m->sc.c);
        vtop->sym = m;
        if (m->r & VT_SYM)
            vtop->c.i = 0;
        {
            CType pt = char_pointer_type;
            vset(&pt, VT_CONST | VT_SYM, addr);
            vtop->sym = NULL;
            vtop->c.i = addr;
        }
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
        tpp_pre_call(ov, nreal, 1, "constructor");
        if ((vtop->type.t & VT_BTYPE) != VT_STRUCT)
            vpop(); /* constructors return void */
        else
            vpop();
    } else {
        next(); /* '(' */
        if (tok != ')')
            tcc_error("no matching constructor for temporary");
        skip(')');
        /* zero-initialize the temporary */
        {
            Sym *memset_fn;
            CType ft;
            ft.t = VT_VOID;
            memset_fn = external_global_sym(
                tok_alloc("memset", 6)->tok, &ft, 0);
            vset(&memset_fn->type, memset_fn->r, memset_fn->sc.c);
            vtop->sym = memset_fn;
            if (memset_fn->r & VT_SYM)
                vtop->c.i = 0;
            {
                CType pt = char_pointer_type;
                vset(&pt, VT_CONST | VT_SYM, addr);
                vtop->c.i = addr;
            }
            vpushi(0);
            vpushi(size);
            gfunc_call(3);
            vpop();
        }
    }
    vset(&ot, VT_LOCAL | VT_LVAL, addr);
}

/* the zero-argument constructor of a class, or NULL */
static Sym *tpp_default_ctor(Sym *cls)
{""")

# ---- temporary construction at expression sites ----
old = """        tpp_global_only = 0;
        if (!s || IS_ASM_SYM(s)) {"""
assert src.count(old) == 1
src = src.replace(old, """        tpp_global_only = 0;
        /* T++: class temporary `S(...)` */
        if (s && (s->v & SYM_STRUCT) && tok == '(') {
            tpp_temporary(s);
            break;
        }
        if (!s && tok == '(' && (tcc_state->filetype == AFF_TYPE_CXX)) {
            Sym *ts4 = tpp_class_by_name_tok(t);
            if (!ts4)
                ts4 = struct_find(t);
            if (ts4 && ((ts4->type.t & VT_BTYPE) == VT_STRUCT ||
                        (ts4->type.t & VT_BTYPE) == VT_UNION)) {
                tpp_temporary(ts4);
                break;
            }
        }
        if (!s || IS_ASM_SYM(s)) {""")

# ---- tpp_do_call: struct returns ----
old = """    skip(')');
    gfunc_call(nb_args);
    ret.type = fn->type.ref->type; /* return type */
    ret.r2 = VT_CONST;
    if ((ret.type.t & VT_BTYPE) == VT_STRUCT)
        tcc_error("T++ v1: methods returning class objects not supported");
    ret.r = is_float(ret.type.t) ? reg_fret(ret.type.t) : REG_IRET;
    ret.c.i = 0;
    vsetc(&ret.type, ret.r, &ret.c);
    vtop->r2 = ret.r2;
    if (ret.type.t & VT_REFERENCE) {
        vtop->type.t &= ~VT_REFERENCE;
        indir();
    }
}"""
assert src.count(old) == 1
src = src.replace(old, """    skip(')');
    ret.type = fn->type.ref->type; /* return type */
    ret.r2 = VT_CONST;
    if ((ret.type.t & VT_BTYPE) == VT_STRUCT) {
        /* T++: class object returns via the C sret protocol */
        int ret_nregs2, ret_align2 = 0, regsize2 = 0, sret_slot = 0;
        int variadic2 = (fn->type.ref->sc.f.func_type == FUNC_ELLIPSIS);
        ret_nregs2 = gfunc_sret(&ret.type, variadic2, &ret.type,
                               &ret_align2, &regsize2);
        if (!ret_nregs2) {
            int size2, align2;
            size2 = type_size(&ret.type, &align2);
            loc = (loc - size2) & -align2;
            sret_slot = loc;
            /* hidden return slot goes right above the fn slot */
            vseti(VT_LOCAL, sret_slot);
            {
                SValue tmp = *vtop;
                SValue *p = vtop - nb_args;
                memmove(p + 1, p, nb_args * sizeof(SValue));
                *p = tmp;
            }
            nb_args++;
        }
        gfunc_call(nb_args);
        if (ret_nregs2) {
            int r2, size2, align2, addr2, offset2;
            for (r2 = ret.r + ret_nregs2; r2-- > ret.r;) {
                vsetc(&ret.type, r2, &ret.c);
                vtop->r2 = ret.r2;
            }
            size2 = type_size(&ret.type, &align2);
            if (regsize2 > align2)
                align2 = regsize2;
            loc = (loc - size2) & -align2;
            addr2 = loc;
            offset2 = 0;
            for (;;) {
                vset(&ret.type, VT_LOCAL | VT_LVAL, addr2 + offset2);
                vswap();
                vstore();
                vtop--;
                if (--ret_nregs2 == 0)
                    break;
                offset2 += regsize2;
            }
            vset(&ret.type, VT_LOCAL | VT_LVAL, addr2);
        } else {
            vset(&ret.type, VT_LOCAL | VT_LVAL, sret_slot);
        }
        return;
    }
    gfunc_call(nb_args);
    ret.r = is_float(ret.type.t) ? reg_fret(ret.type.t) : REG_IRET;
    ret.c.i = 0;
    vsetc(&ret.type, ret.r, &ret.c);
    vtop->r2 = ret.r2;
    if (ret.type.t & VT_REFERENCE) {
        vtop->type.t &= ~VT_REFERENCE;
        indir();
    }
}""")

open('tccgen.c','w').write(src)
print("PATCH T2-B2 applied")
