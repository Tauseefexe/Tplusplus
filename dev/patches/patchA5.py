#!/usr/bin/env python3
# T++ PATCH A part 5: qualified lookup in expressions, static access,
# decl0 qualified definitions (out-of-class methods + static member data).
src = open('t++gen.c').read()

# ---- 0) tpp_find_field2 helper: add near tpp_find_method2 ----
old = """static Sym *tpp_find_method(Sym *cls, int name_tok)
{
    return tpp_find_method2(cls, name_tok, NULL);
}"""
assert src.count(old) == 1
src = src.replace(old, """static Sym *tpp_find_method(Sym *cls, int name_tok)
{
    return tpp_find_method2(cls, name_tok, NULL);
}

/* find a data field up the base chain; *ownerp (may be NULL) gets the
   class that defines it */
static Sym *tpp_find_field2(Sym *cls, int name, Sym **ownerp)
{
    Sym *o;
    for (o = cls; o; ) {
        TppClass *r;
        CType t;
        Sym *f;
        t.t = VT_STRUCT;
        t.ref = o;
        f = find_field(&t, name);
        if (f) {
            if (ownerp)
                *ownerp = o;
            return f;
        }
        r = tpp_class_find(o);
        o = r ? r->base : NULL;
    }
    return NULL;
}""")

# ---- 1) unary(): global-only flag for `::x` ----
old = "static int tpp_class_kw;        /* 'class' vs 'struct' default visibility */"
assert src.count(old) == 1
src = src.replace(old, "static int tpp_class_kw;        /* 'class' vs 'struct' default visibility */\nstatic int tpp_global_only;     /* `::x` global scope lookup */")

old = """    default:
    tok_identifier:
        t = tok;
        next();
        if (t < TOK_UIDENT)
            expect("identifier");
        s = sym_find(t);
        if (!s && in_method) {
            /* T++: unqualified member access inside a method = this->member */
            Sym *ts = sym_find(tpp_get_this_tok());
            Sym *f = ts ? find_field(&cur_class_type, t) : NULL;
            if (f) {"""
assert src.count(old) == 1
src = src.replace(old, """    default:
    tok_identifier:
        t = tok;
        next();
        if (t < TOK_UIDENT)
            expect("identifier");
        s = sym_find(t);
        if (tok == TOK_DCOLON) {
            /* T++: `S::n`, `S::f(...)`, `E::x` */
            int q = t;
            Sym *qcls;
            TppStatic *st;
            next();
            if (tok < TOK_UIDENT)
                expect("identifier after '::'");
            t = tok;
            next();
            qcls = tpp_class_by_name_tok(q);
            if (qcls) {
                st = tpp_static_find(qcls, t);
                if (st) {
                    int vis = st->vis;
                    if (vis >= TPP_VIS_PRIVATE && cur_class_sym != qcls &&
                        !(vis == TPP_VIS_PROTECTED && tpp_is_derived(qcls, cur_class_sym)))
                        tpp_error("member '%s' is %s in '%s'",
                                  get_tok_str(t, NULL),
                                  vis == TPP_VIS_PRIVATE ? "private" : "protected",
                                  tpp_class_name(qcls));
                    s = st->is_method ? st->sym : tpp_static_sym(st);
                    if (!s)
                        tpp_error("static member '%s' used before definition",
                                  get_tok_str(t, NULL));
                } else {
                    Sym *owner;
                    s = tpp_find_method2(qcls, t, &owner);
                    if (s)
                        tpp_error("T++ v1: unbound member function pointers ('%s') not supported",
                                  get_tok_str(t, NULL));
                    tpp_error("no member '%s' in '%s'",
                              get_tok_str(t, NULL), tpp_class_name(qcls));
                }
            } else {
                /* enum scope: `E::x` behaves like plain `x` */
                s = sym_find(t);
                if (!s)
                    tpp_error("'%s' undeclared", get_tok_str(t, NULL));
            }
            tpp_global_only = 0;
        }
        if (!s && in_method && !tpp_global_only) {
            /* T++: unqualified member access inside a method = this->member */
            Sym *ts = sym_find(tpp_get_this_tok());
            Sym *f = ts ? tpp_find_field2(cur_class_sym, t, NULL) : NULL;
            if (f) {""")

# ---- 2) unqualified: static + method fallback ----
old = """                vtop->type = f->type;
                if (!(vtop->type.t & VT_ARRAY))
                    vtop->r |= lvalue_type(vtop->type.t);
                break;
            }
        }"""
assert src.count(old) == 1
src = src.replace(old, """                vtop->type = f->type;
                if (!(vtop->type.t & VT_ARRAY))
                    vtop->r |= lvalue_type(vtop->type.t);
                break;
            }
            {
                TppStatic *st = tpp_static_find(cur_class_sym, t);
                if (st && st->sym) {
                    /* unqualified static member of the class */
                    s = st->sym;
                } else {
                    Sym *m = tpp_find_method(cur_class_sym, t);
                    if (m) {
                        /* unqualified method call: [func][this] */
                        vset(&ts->type, ts->r, ts->sc.c);
                        vtop->sym = ts;
                        vset(&m->type, m->r, m->sc.c);
                        vtop->sym = m;
                        if (m->r & VT_SYM)
                            vtop->c.i = 0;
                        vswap();
                        vtop->type = char_pointer_type;
                        tpp_do_call(m);
                        tpp_global_only = 0;
                        break;
                    }
                }
            }
        }
        tpp_global_only = 0;""")

open('t++gen.c','w').write(src)
print("A5 part 1 in")
