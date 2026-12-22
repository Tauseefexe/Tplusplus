#!/usr/bin/env python3
# T++ PATCH D: function overloading.
# Overload sets keyed (class-or-NULL, name tok); only sets are mangled
# with Itanium-style parameter codes; per-argument resolution at calls.
src = open('t++gen.c').read()

# ---------------------------------------------------------------- machinery
old = "/* C++-style mangle: _ZN<len>Class<len>nameE ; ctor: _ZN<len>ClassC1E ;"
assert src.count(old) == 1
mach = r'''/* ---- function overload sets (T++ patch D) ---- */
#define TPP_OVL_MAX 16
typedef struct TppOvl {
    Sym *cls;      /* NULL = free functions */
    int name_tok;  /* 0 = constructor, -1 = destructor */
    Sym *fns[TPP_OVL_MAX];
    int nb;
} TppOvl;

static TppOvl **tpp_ovls;
static int nb_tpp_ovls;
static TokenString *tpp_def_get(Sym *p);                    /* fwd */
static int tpp_fill_defaults(Sym *func, Sym *sa, int nb_args); /* fwd */
static void gfunc_param_typed(Sym *func, Sym *arg);         /* fwd */

static TppOvl *tpp_ovl_get(Sym *cls, int name_tok)
{
    int i;
    for (i = 0; i < nb_tpp_ovls; i++)
        if (tpp_ovls[i]->cls == cls && tpp_ovls[i]->name_tok == name_tok)
            return tpp_ovls[i];
    {
        TppOvl *ov = (TppOvl*)tpp_malloc(sizeof(TppOvl));
        ov->cls = cls;
        ov->name_tok = name_tok;
        ov->nb = 0;
        dynarray_add(&tpp_ovls, &nb_tpp_ovls, ov);
        return ov;
    }
}

static TppOvl *tpp_ovl_find(Sym *cls, int name_tok)
{
    int i;
    for (i = 0; i < nb_tpp_ovls; i++)
        if (tpp_ovls[i]->cls == cls && tpp_ovls[i]->name_tok == name_tok &&
            tpp_ovls[i]->nb > 0)
            return tpp_ovls[i];
    return NULL;
}

static TppOvl *tpp_ovl_by_member(Sym *fn)
{
    int i, j;
    if (!fn)
        return NULL;
    for (i = 0; i < nb_tpp_ovls; i++)
        for (j = 0; j < tpp_ovls[i]->nb; j++)
            if (tpp_ovls[i]->fns[j] == fn)
                return tpp_ovls[i];
    return NULL;
}

/* Itanium-style type code: i d f c P1S R... ('v' reserved for no params) */
static void tpp_type_code(char *buf, int size, int *pos, CType *t, int depth)
{
    int b, p;
    if (*pos >= size - 8 || depth > 3)
        return;
    if (t->t & VT_REFERENCE) {
        CType t2 = *t;
        t2.t &= ~VT_REFERENCE;
        buf[(*pos)++] = 'R';
        tpp_type_code(buf, size, pos, &t2, depth + 1);
        return;
    }
    b = t->t & VT_BTYPE;
    if (b == VT_ARRAY) {
        CType t2 = *t;
        t2.t = (t->t & ~VT_BTYPE & ~VT_ARRAY) | VT_PTR;
        tpp_type_code(buf, size, pos, &t2, depth + 1);
        return;
    }
    if (b == VT_PTR) {
        CType *pt = pointed_type((CType*)t);
        buf[(*pos)++] = 'P';
        if (pt)
            tpp_type_code(buf, size, pos, pt, depth + 1);
        else
            buf[(*pos)++] = 'v';
        return;
    }
    p = *pos;
    switch (b) {
    case VT_VOID:   buf[p] = 'v'; break;
    case VT_BOOL:   buf[p] = 'b'; break;
    case VT_BYTE:   buf[p] = (t->t & VT_UNSIGNED) ? 'h' : 'c'; break;
    case VT_SHORT:  buf[p] = (t->t & VT_UNSIGNED) ? 't' : 's'; break;
    case VT_INT:    buf[p] = (t->t & VT_UNSIGNED) ? 'j' : 'i'; break;
    case VT_LLONG:  buf[p] = (t->t & VT_UNSIGNED) ? 'y' : 'x'; break;
    case VT_FLOAT:  buf[p] = 'f'; break;
    case VT_DOUBLE: buf[p] = 'd'; break;
    case VT_LDOUBLE:buf[p] = 'e'; break;
    case VT_STRUCT: case VT_UNION: {
        const char *nm;
        int l;
        if (!t->ref) { buf[p] = 'v'; break; }
        nm = tpp_class_name(t->ref);
        l = (int)strlen(nm);
        if (p + 1 + l >= size - 4) { buf[p] = 'v'; break; }
        sprintf(buf + p, "%d%s", l, nm);
        *pos = p + (int)strlen(buf + p);
        return;
    }
    default:
        buf[p] = 'v';
        break;
    }
    *pos = p + 1;
}

/* parameter codes of a function (fref->next chain; skips hidden this) */
static void tpp_sig_codes(char *buf, int size, Sym *params)
{
    int pos = 0;
    Sym *p = params;
    if (p && (p->v & ~SYM_FIELD) == tpp_get_this_tok())
        p = p->next;
    if (!p) {
        buf[0] = 'v';
        buf[1] = 0;
        return;
    }
    if (p->type.t & VT_VOID) {
        buf[0] = 'v';
        buf[1] = 0;
        return;
    }
    for (; p; p = p->next)
        tpp_type_code(buf, size, &pos, &p->type, 0);
    buf[pos] = 0;
}

/* rename a function sym (in place) including its ELF symtab entry */
static void tpp_rename_sym(Sym *fn, int new_tok)
{
    if (fn->v == new_tok)
        return;
    fn->v = new_tok;
    if (fn->sc.c) {
        ElfW(Sym) *esym = elfsym(fn);
        if (esym)
            esym->st_name = put_elf_str(symtab_section->link,
                                        get_tok_str(new_tok, NULL));
    }
}

/* mangled name for overload-set member i */
static void tpp_ovl_rename(TppOvl *ov, int i)
{
    char buf[512], codes[256];
    Sym *fn = ov->fns[i];
    const char *cn, *nm;
    tpp_sig_codes(codes, sizeof codes, fn->type.ref->next);
    if (!ov->cls) {
        nm = get_tok_str(ov->name_tok, NULL);
        snprintf(buf, sizeof buf, "_Z%d%s%s", (int)strlen(nm), nm, codes);
    } else {
        cn = tpp_class_name(ov->cls);
        if (ov->name_tok == 0)
            snprintf(buf, sizeof buf, "_ZN%d%sC1E%s", (int)strlen(cn), cn, codes);
        else if (ov->name_tok == -1)
            snprintf(buf, sizeof buf, "_ZN%d%sD1E%s", (int)strlen(cn), cn, codes);
        else {
            nm = get_tok_str(ov->name_tok, NULL);
            snprintf(buf, sizeof buf, "_ZN%d%s%d%sE%s", (int)strlen(cn), cn,
                     (int)strlen(nm), nm, codes);
        }
    }
    tpp_rename_sym(fn, tok_alloc(buf, strlen(buf))->tok);
}

static Sym *tpp_ovl_find_sig(TppOvl *ov, CType *type)
{
    char c1[256], c2[256];
    int i;
    tpp_sig_codes(c1, sizeof c1, type->ref->next);
    for (i = 0; i < ov->nb; i++) {
        tpp_sig_codes(c2, sizeof c2, ov->fns[i]->type.ref->next);
        if (!strcmp(c1, c2))
            return ov->fns[i];
    }
    return NULL;
}

/* register fn in the set; returns existing member on signature reuse */
static Sym *tpp_ovl_add(TppOvl *ov, Sym *fn, CType *ftype)
{
    int i;
    Sym *dup = tpp_ovl_find_sig(ov, ftype);
    if (dup)
        return dup;
    if (!ov->cls && ov->nb > 0) {
        /* free overloads must share one return type in T++ v1 */
        int b1 = ftype->ref->type.t & VT_BTYPE;
        int b2 = ov->fns[0]->type.ref->type.t & VT_BTYPE;
        if (b1 != b2)
            tpp_error("T++ v1: overloaded functions must share a return type");
    }
    if (ov->nb >= TPP_OVL_MAX)
        tpp_error("T++ v1: too many overloads of '%s'",
                  get_tok_str(ov->name_tok, NULL));
    ov->fns[ov->nb++] = fn;
    if (ov->nb == 2) {
        for (i = 0; i < ov->nb; i++)
            tpp_ovl_rename(ov, i);   /* mangle only overload sets */
    } else if (ov->nb > 2) {
        tpp_ovl_rename(ov, ov->nb - 1);
    }
    return fn;
}

static int tpp_is_int_btype(int b)
{
    return b == VT_BOOL || b == VT_BYTE || b == VT_SHORT ||
           b == VT_INT || b == VT_LLONG;
}

/* match rank: 0 exact-ish, 1 integral/float conversion, 2 loose, -1 none */
static int tpp_match_rank(CType *a, CType *param)
{
    int ta = a->t, tp = param->t;
    int ba, bp;
    if (tp & VT_REFERENCE) {
        tp &= ~VT_REFERENCE;
    }
    ba = ta & VT_BTYPE;
    bp = tp & VT_BTYPE;
    if (ba == VT_ARRAY)
        ba = VT_PTR;
    if (bp == VT_ARRAY)
        bp = VT_PTR;
    if (ba == bp) {
        if (ba == VT_PTR) {
            CType *pa = pointed_type((CType*)a);
            CType *pp = pointed_type((CType*)param);
            int ka = pa ? (pa->t & VT_BTYPE) : 0;
            int kp = pp ? (pp->t & VT_BTYPE) : 0;
            if (ka == kp)
                return 0;
            return 2;
        }
        if (ba == VT_STRUCT || ba == VT_UNION)
            return a->ref == param->ref ? 0 : 2;
        return ((ta ^ tp) & VT_UNSIGNED) ? 1 : 0;
    }
    if (tpp_is_int_btype(ba) && tpp_is_int_btype(bp))
        return 1;
    if (is_float(ba) && is_float(bp))
        return 1;
    if ((tpp_is_int_btype(ba) && is_float(bp)) ||
        (is_float(ba) && tpp_is_int_btype(bp)))
        return 2;
    if (ba == VT_PTR && bp == VT_PTR)
        return 2;
    return -1;
}

static Sym *tpp_ovl_resolve(TppOvl *ov, SValue *args, int nreal, const char *ctx)
{
    int i, j, best_score = 1 << 30, best_total = 1 << 30;
    int best_i = -1, nbest = 0;
    for (i = 0; i < ov->nb; i++) {
        Sym *fn = ov->fns[i];
        Sym *fref = fn->type.ref;
        Sym *p = fref->next, *q;
        int total = 0, required = 0, score = 0, ok = 1;
        int seen_default = 0;
        if (p && (p->v & ~SYM_FIELD) == tpp_get_this_tok())
            p = p->next;
        for (q = p; q; q = q->next) {
            total++;
            if (tpp_def_get(q))
                seen_default = 1;
            else if (!seen_default)
                required = total;
        }
        if (nreal > total) {
            if (fref->sc.f.func_type != FUNC_ELLIPSIS || nreal < required)
                continue;
        } else if (nreal < required) {
            continue;
        }
        q = p;
        for (j = 0; j < nreal; j++) {
            int rk;
            if (q) {
                rk = tpp_match_rank(&args[j].type, &q->type);
                q = q->next;
            } else {
                rk = 2; /* ellipsis */
            }
            if (rk < 0) {
                ok = 0;
                break;
            }
            score += rk;
        }
        if (!ok)
            continue;
        if (fref->sc.f.func_type == FUNC_ELLIPSIS)
            score += 1;
        {
            int better = (score < best_score) ||
                         (score == best_score && total < best_total);
            int equal = (score == best_score && total == best_total);
            if (better) {
                best_score = score;
                best_total = total;
                best_i = i;
                nbest = 1;
            } else if (equal) {
                nbest++;
            }
        }
    }
    if (best_i < 0)
        tpp_error("no matching function for call to '%s'", ctx);
    if (nbest > 1)
        tpp_error("call to overloaded '%s' is ambiguous", ctx);
    return ov->fns[best_i];
}

/* after the raw arguments are parsed (top nreal entries), pick the
   overload, rewrite the function slot at vtop-*nb_args, convert the
   arguments and fill defaults; updates *nb_args */
static Sym *tpp_ovl_finish(TppOvl *ov, int nreal, int *nb_args,
                           const char *ctx)
{
    SValue *arg0 = vtop - nreal + 1;
    SValue *fs = vtop - *nb_args;
    Sym *best = tpp_ovl_resolve(ov, arg0, nreal, ctx);
    Sym *fref = best->type.ref;
    Sym *sa;
    int i;
    fs->sym = best;
    fs->type = best->type;
    fs->r = best->r;
    fs->r2 = VT_CONST;
    fs->c.i = 0;
    sa = fref->next;
    if (sa && (sa->v & ~SYM_FIELD) == tpp_get_this_tok())
        sa = sa->next;
    for (i = 0; i < nreal; i++) {
        SValue *save = vtop;
        vtop = &arg0[i];
        gfunc_param_typed(fref, sa);
        vtop = save;
        if (sa)
            sa = sa->next;
    }
    if (sa) {
        *nb_args = tpp_fill_defaults(fref, sa, *nb_args);
        while (sa && tpp_def_get(sa))
            sa = sa->next;
    }
    if (sa)
        tpp_error("too few arguments to %s", ctx);
    return best;
}

/* the zero-argument constructor of a class, or NULL */
static Sym *tpp_default_ctor(Sym *cls)
{
    TppOvl *ov = tpp_ovl_find(cls, 0);
    Sym *ctor = NULL;
    int i;
    if (ov) {
        for (i = 0; i < ov->nb; i++) {
            Sym *p = ov->fns[i]->type.ref->next;
            if (p && (p->v & ~SYM_FIELD) == tpp_get_this_tok())
                p = p->next;
            if (!p)
                return ov->fns[i];
        }
        return NULL;
    }
    {
        TppClass *r = tpp_class_find(cls);
        ctor = r ? r->ctor : NULL;
    }
    return ctor;
}

/* overload-aware symbol for a free function declaration/definition */
static Sym *tpp_ovl_free_sym(int v, CType *type, AttributeDef *ad, int r,
                             int is_def)
{
    TppOvl *ov;
    Sym *s;
    if (tpp_state->filetype != AFF_TYPE_CXX ||
        (type->t & VT_BTYPE) != VT_FUNC)
        return is_def ? external_global_sym(v, type, 0)
                      : external_sym(v, type, r, ad);
    ov = tpp_ovl_get(NULL, v);
    s = tpp_ovl_find_sig(ov, type);
    if (s)
        return s;
    if (ov->nb == 0) {
        s = is_def ? external_global_sym(v, type, 0)
                   : external_sym(v, type, r, ad);
    } else {
        char buf[512], codes[256];
        const char *nm = get_tok_str(v, NULL);
        int mtok;
        tpp_sig_codes(codes, sizeof codes, type->ref->next);
        snprintf(buf, sizeof buf, "_Z%d%s%s", (int)strlen(nm), nm, codes);
        mtok = tok_alloc(buf, strlen(buf))->tok;
        s = is_def ? external_global_sym(mtok, type, 0)
                   : external_sym(mtok, type, r, ad);
    }
    tpp_ovl_add(ov, s, type);
    return s;
}

'''
src = src.replace(old, mach + old)

# ------------------------------------------------- tpp_find_method2 rewrite
old = """static Sym *tpp_find_method2(Sym *cls, int name_tok, Sym **owner_clsp)
{
    char buf[512];
    int mtok;
    Sym *o;
    TppClass *r;
    for (o = cls; o; ) {
        r = tpp_class_find(o);
        mtok = tpp_mangle(buf, sizeof buf, tpp_class_name(o),
                          get_tok_str(name_tok, NULL), 0);
        {
            Sym *fn = sym_find(mtok);
            if (fn) {
                if (owner_clsp)
                    *owner_clsp = o;
                return fn;
            }
        }
        if (!r)
            break;
        o = r->base;
    }
    return NULL;
}"""
assert src.count(old) == 1, "find_method2"
src = src.replace(old, """static Sym *tpp_find_method2(Sym *cls, int name_tok, Sym **owner_clsp)
{
    Sym *o;
    for (o = cls; o; ) {
        TppOvl *ov = tpp_ovl_find(o, name_tok);
        if (ov) {
            if (owner_clsp)
                *owner_clsp = o;
            return ov->fns[0];
        }
        {
            TppClass *r = tpp_class_find(o);
            if (!r)
                break;
            o = r->base;
        }
    }
    return NULL;
}""")

# -------------------------------------------- tpp_compile_method: fn symbol
old = """    /* the mangled method is an ordinary global function */
    ftype.t = VT_FUNC;
    ftype.ref = fref;
    fn = external_global_sym(mtok, &ftype, 0);"""
assert src.count(old) == 1, "fn creation"
src = src.replace(old, """    /* the mangled method is an ordinary global function */
    ftype.t = VT_FUNC;
    ftype.ref = fref;
    {
        /* overload-aware symbol (patch D) */
        TppOvl *ov = tpp_ovl_get(cls, is_dtor ? -1 : (is_ctor ? 0 : name_v));
        if (tpp_ovl_find_sig(ov, &ftype)) {
            if (is_dtor)
                tpp_error("destructor already defined");
            if (is_ctor)
                tpp_error("constructor already defined");
            tpp_error("member function already defined");
        }
        if (ov->nb == 0) {
            fn = external_global_sym(mtok, &ftype, 0);
        } else {
            char buf2[512], codes[256];
            const char *cn = tpp_class_name(cls);
            tpp_sig_codes(codes, sizeof codes, fref->next);
            if (is_ctor)
                snprintf(buf2, sizeof buf2, "_ZN%d%sC1E%s",
                         (int)strlen(cn), cn, codes);
            else if (is_dtor)
                snprintf(buf2, sizeof buf2, "_ZN%d%sD1E%s",
                         (int)strlen(cn), cn, codes);
            else
                snprintf(buf2, sizeof buf2, "_ZN%d%s%d%sE%s",
                         (int)strlen(cn), cn,
                         (int)strlen(get_tok_str(name_v, NULL)),
                         get_tok_str(name_v, NULL), codes);
            fn = external_global_sym(tok_alloc(buf2, strlen(buf2))->tok,
                                     &ftype, 0);
        }
        tpp_ovl_add(ov, fn, &ftype);
    }""")

# ctor/dtor bookkeeping: allow overloaded ctors; default ctor = zero-arg
old = """    if (is_ctor) {
        TppClass *reg = tpp_class_get(cls);
        if (reg->ctor && reg->ctor != fn)
            tpp_error("constructor already defined");
        reg->ctor = fn;
    }"""
assert src.count(old) == 1, "ctor bookkeeping"
src = src.replace(old, """    if (is_ctor) {
        TppClass *reg = tpp_class_get(cls);
        if (!reg->ctor)
            reg->ctor = fn;
    }""")

# ------------------------------------------- virt registration: match overloads
old = """        while (oc && idx < 0) {
            TppClass *br = tpp_class_find(oc);
            Sym *m = is_dtor ? (br ? br->dtor : NULL)
                             : tpp_find_method2(oc, name_v, NULL);
            int i2;
            if (br && m) {
                for (i2 = 0; i2 < br->nb_virt; i2++)
                    if (br->virt[i2] == m) { idx = i2; break; }
            }
            oc = br ? br->base : NULL;
        }"""
assert src.count(old) == 1, "virt loop"
src = src.replace(old, """        while (oc && idx < 0) {
            TppClass *br = tpp_class_find(oc);
            int i2;
            if (br && is_dtor) {
                Sym *m = br->dtor;
                if (m) {
                    for (i2 = 0; i2 < br->nb_virt; i2++)
                        if (br->virt[i2] == m) { idx = i2; break; }
                }
            } else if (br) {
                TppOvl *ov = tpp_ovl_find(oc, name_v);
                if (ov) {
                    for (i2 = 0; i2 < ov->nb && idx < 0; i2++) {
                        Sym *mm = ov->fns[i2];
                        int i3;
                        for (i3 = 0; i3 < br->nb_virt; i3++)
                            if (br->virt[i3] == mm) { idx = i3; break; }
                    }
                }
            }
            oc = br ? br->base : NULL;
        }""")

# ------------------------------------------------- default construct: zero-arg
old = """    ctor = reg->ctor;
    if (ctor) {
        vset(&obj->type, obj->r, obj->sc.c);"""
assert src.count(old) == 1, "default construct"
src = src.replace(old, """    ctor = tpp_default_ctor(cls);
    if (!ctor && tpp_ovl_find(cls, 0))
        tpp_error("no default constructor for '%s'", tpp_class_name(cls));
    if (ctor) {
        vset(&obj->type, obj->r, obj->sc.c);""")

# ------------------------------------------------- tok_identifier fallback
old = """        s = sym_find(t);
        if (tok == ':') {"""
assert src.count(old) == 1, "tok_identifier"
src = src.replace(old, """        s = sym_find(t);
        if (!s && tpp_state->filetype == AFF_TYPE_CXX) {
            /* overload-set member was renamed (e.g. _Z1fi) */
            TppOvl *ovl_ = tpp_ovl_find(NULL, t);
            if (ovl_)
                s = ovl_->fns[0];
        }
        if (tok == ':') {""")

# ------------------------------------------------- free call site
old = """            if (tok != ')') {
                for(;;) {
                    expr_eq();
                    gfunc_param_typed(s, sa);
                    nb_args++;
                    if (sa)
                        sa = sa->next;
                    if (tok == ')')
                        break;
                    skip(',');
                }
            }
            if (sa) {
                nb_args = tpp_fill_defaults(s, sa, nb_args);
                while (sa && tpp_def_get(sa))
                    sa = sa->next;
            }
            if (sa)
                tpp_error("too few arguments to function");
            skip(')');
            gfunc_call(nb_args);"""
assert src.count(old) == 1, "free call"
src = src.replace(old, """            {
                /* overload sets: resolve after the arguments are parsed */
                TppOvl *ov = (tpp_state->filetype == AFF_TYPE_CXX && vtop->sym)
                             ? tpp_ovl_by_member(vtop->sym) : NULL;
                int defer = (ov && ov->nb >= 2);
                int nfix = nb_args;
                if (defer) {
                    if (tok != ')') {
                        for (;;) {
                            expr_eq();
                            nb_args++;
                            if (tok == ')')
                                break;
                            skip(',');
                        }
                    }
                } else {
                    if (tok != ')') {
                        for (;;) {
                            expr_eq();
                            gfunc_param_typed(s, sa);
                            nb_args++;
                            if (sa)
                                sa = sa->next;
                            if (tok == ')')
                                break;
                            skip(',');
                        }
                    }
                    if (sa) {
                        nb_args = tpp_fill_defaults(s, sa, nb_args);
                        while (sa && tpp_def_get(sa))
                            sa = sa->next;
                    }
                    if (sa)
                        tpp_error("too few arguments to function");
                }
                skip(')');
                if (defer) {
                    tpp_ovl_finish(ov, nb_args - nfix, &nb_args,
                                   get_tok_str(ov->name_tok, NULL));
                }
            }
            gfunc_call(nb_args);""")

# ------------------------------------------------- tpp_do_call
old = """    sa = fn->type.ref->next->next; /* parameters after hidden 'this' */
    if (tok != ')') {
        for (;;) {
            expr_eq();
            gfunc_param_typed(fn->type.ref, sa);
            nb_args++;
            if (sa)
                sa = sa->next;
            if (tok == ')')
                break;
            skip(',');
        }
    }
    if (sa) {
        nb_args = tpp_fill_defaults(fn->type.ref, sa, nb_args);
        while (sa && tpp_def_get(sa))
            sa = sa->next;
    }
    if (sa)
        tpp_error("too few arguments to method call");
    skip(')');
    gfunc_call(nb_args);"""
assert src.count(old) == 1, "tpp_do_call"
src = src.replace(old, """    sa = fn->type.ref->next->next; /* parameters after hidden 'this' */
    {
        TppOvl *ov = (tpp_state->filetype == AFF_TYPE_CXX)
                     ? tpp_ovl_by_member(fn) : NULL;
        int defer = (ov && ov->nb >= 2);
        if (defer) {
            if (tok != ')') {
                for (;;) {
                    expr_eq();
                    nb_args++;
                    if (tok == ')')
                        break;
                    skip(',');
                }
            }
            fn = tpp_ovl_finish(ov, nb_args - 1, &nb_args,
                                ov->name_tok ? get_tok_str(ov->name_tok, NULL)
                                             : "constructor");
            sa = NULL;
        } else {
            if (tok != ')') {
                for (;;) {
                    expr_eq();
                    gfunc_param_typed(fn->type.ref, sa);
                    nb_args++;
                    if (sa)
                        sa = sa->next;
                    if (tok == ')')
                        break;
                    skip(',');
                }
            }
            if (sa) {
                nb_args = tpp_fill_defaults(fn->type.ref, sa, nb_args);
                while (sa && tpp_def_get(sa))
                    sa = sa->next;
            }
            if (sa)
                tpp_error("too few arguments to method call");
        }
    }
    skip(')');
    gfunc_call(nb_args);""")

# ------------------------------------------------- new S(args)
old = """            Sym *sa = ctor->type.ref->next->next;
            SValue obj = *vtop;
            int nb = 1;
            next();
            vset(&ctor->type, ctor->r, ctor->sc.c);
            vtop->sym = ctor;
            if (ctor->r & VT_SYM)
                vtop->c.i = 0;
            {
                SValue t = obj;
                vsetc(&t.type, t.r, &t.c);
                vtop->sym = t.sym;
                vtop->r2 = t.r2;
            }
            if (tok != ')') {
                for (;;) {
                    expr_eq();
                    gfunc_param_typed(ctor->type.ref, sa);
                    nb++;
                    if (sa) sa = sa->next;
                    if (tok == ')') break;
                    skip(',');
                }
            }
            skip(')');
            gfunc_call(nb);"""
assert src.count(old) == 1, "new args"
src = src.replace(old, """            Sym *sa = ctor->type.ref->next->next;
            SValue obj = *vtop;
            int nb = 1;
            next();
            vset(&ctor->type, ctor->r, ctor->sc.c);
            vtop->sym = ctor;
            if (ctor->r & VT_SYM)
                vtop->c.i = 0;
            {
                SValue t = obj;
                vsetc(&t.type, t.r, &t.c);
                vtop->sym = t.sym;
                vtop->r2 = t.r2;
            }
            {
                TppOvl *ov = (tpp_state->filetype == AFF_TYPE_CXX)
                             ? tpp_ovl_by_member(ctor) : NULL;
                int defer = (ov && ov->nb >= 2);
                if (defer) {
                    if (tok != ')') {
                        for (;;) {
                            expr_eq();
                            nb++;
                            if (tok == ')') break;
                            skip(',');
                        }
                    }
                    tpp_ovl_finish(ov, nb - 1, &nb, "constructor");
                    sa = NULL;
                } else {
                    if (tok != ')') {
                        for (;;) {
                            expr_eq();
                            gfunc_param_typed(ctor->type.ref, sa);
                            nb++;
                            if (sa) sa = sa->next;
                            if (tok == ')') break;
                            skip(',');
                        }
                    }
                }
            }
            skip(')');
            gfunc_call(nb);""")

# ------------------------------------------------- decl0 definition path
old = """                /* put function symbol */
                sym = external_global_sym(v, &type, 0);"""
assert src.count(old) == 1, "decl0 def"
src = src.replace(old, """                /* put function symbol */
                sym = tpp_ovl_free_sym(v, &type, &ad, 0, 1);""")

# ------------------------------------------------- decl0 declaration path
old = """                        type.t |= VT_EXTERN;
                        sym = external_sym(v, &type, r, &ad);"""
assert src.count(old) == 1, "decl0 decl"
src = src.replace(old, """                        type.t |= VT_EXTERN;
                        sym = tpp_ovl_free_sym(v, &type, &ad, r, 0);""")

open('t++gen.c', 'w').write(src)
print("PATCH D applied")
