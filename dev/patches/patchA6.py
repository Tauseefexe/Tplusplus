#!/usr/bin/env python3
# T++ PATCH A part 6: postfix static/vis checks; decl0 qualified defs.
src = open('tccgen.c').read()

# ---- 1) reset qualifier at type_decl entry ----
old = "static CType *type_decl(CType *type, AttributeDef *ad, int *v, int td)\n{\n"
assert src.count(old) == 1, "type_decl entry not found"
src = src.replace(old, old + "    tpp_decl_qual_tok = 0;\n")

# ---- 2) postfix: chain-aware field lookup + vis + static fallback ----
old = """\t    s = find_field(&vtop->type, tok);
            if (!s) {
                /* T++: method call obj.m(...) or ptr->m(...) */
                Sym *fn = tpp_find_method(vtop->type.ref, tok);
                if (fn) {
                    next(); /* consume method name */
                    /* stack becomes [func][this-pointer] */
                    vset(&fn->type, fn->r, fn->sc.c);
                    vtop->sym = fn;
                    if (fn->r & VT_SYM)
                        vtop->c.i = 0;
                    vswap();
                    vtop->type = char_pointer_type;
                    tpp_do_call(fn);
                    continue;
                }
                tcc_error("field not found: %s",  get_tok_str(tok & ~SYM_FIELD, &tokc));
            }"""
assert src.count(old) == 1
src = src.replace(old, """            {
                Sym *fowner = NULL;
                s = tpp_find_field2(vtop->type.ref, tok, &fowner);
                if (s)
                    tpp_check_vis(s, fowner, "member");
            }
            if (!s) {
                /* T++: static member or method call obj.m(...) / ptr->m(...) */
                Sym *cls0 = vtop->type.ref;
                TppStatic *st = tpp_static_find(cls0, tok);
                Sym *owner;
                Sym *fn = tpp_find_method2(cls0, tok, &owner);
                if (st) {
                    int vis = st->vis;
                    if (vis >= TPP_VIS_PRIVATE && cur_class_sym != cls0 &&
                        !(vis == TPP_VIS_PROTECTED && tpp_is_derived(cls0, cur_class_sym)))
                        tcc_error("member '%s' is %s in '%s'",
                                  get_tok_str(tok, NULL),
                                  vis == TPP_VIS_PRIVATE ? "private" : "protected",
                                  tpp_class_name(cls0));
                    next(); /* consume name */
                    vpop(); /* discard the object */
                    s = st->sym ? st->sym : tpp_static_sym(st);
                    vset(&s->type, s->r, s->sc.c);
                    vtop->sym = s;
                    if (s->r & VT_SYM)
                        vtop->c.i = 0;
                    continue;
                }
                if (fn) {
                    if (fn->a.cppvis >= TPP_VIS_PRIVATE &&
                        cur_class_sym != owner &&
                        !(fn->a.cppvis == TPP_VIS_PROTECTED && tpp_is_derived(owner, cur_class_sym)))
                        tcc_error("member '%s' is %s in '%s'",
                                  get_tok_str(tok, NULL),
                                  fn->a.cppvis == TPP_VIS_PRIVATE ? "private" : "protected",
                                  tpp_class_name(owner));
                    next(); /* consume method name */
                    {
                        TppStatic *mst = tpp_static_find(cls0, tok);
                        if (mst && mst->is_method) {
                            /* static method called through an instance */
                            vpop();
                            vset(&fn->type, fn->r, fn->sc.c);
                            vtop->sym = fn;
                            if (fn->r & VT_SYM)
                                vtop->c.i = 0;
                            continue;
                        }
                    }
                    /* stack becomes [func][this-pointer] */
                    vset(&fn->type, fn->r, fn->sc.c);
                    vtop->sym = fn;
                    if (fn->r & VT_SYM)
                        vtop->c.i = 0;
                    vswap();
                    vtop->type = char_pointer_type;
                    tpp_do_call(fn);
                    continue;
                }
                tcc_error("field not found: %s",  get_tok_str(tok & ~SYM_FIELD, &tokc));
            }""")

# NOTE: in the static-method branch above we already consumed tok with next(),
# so look up the registry with the *previous* name.  Fix: capture name first.
old = """                if (fn) {
                    if (fn->a.cppvis >= TPP_VIS_PRIVATE &&
                        cur_class_sym != owner &&
                        !(fn->a.cppvis == TPP_VIS_PROTECTED && tpp_is_derived(owner, cur_class_sym)))
                        tcc_error("member '%s' is %s in '%s'",
                                  get_tok_str(tok, NULL),
                                  fn->a.cppvis == TPP_VIS_PRIVATE ? "private" : "protected",
                                  tpp_class_name(owner));
                    next(); /* consume method name */
                    {
                        TppStatic *mst = tpp_static_find(cls0, tok);
                        if (mst && mst->is_method) {
                            /* static method called through an instance */
                            vpop();
                            vset(&fn->type, fn->r, fn->sc.c);
                            vtop->sym = fn;
                            if (fn->r & VT_SYM)
                                vtop->c.i = 0;
                            continue;
                        }
                    }"""
assert src.count(old) == 1
src = src.replace(old, """                if (fn) {
                    TppStatic *mst = tpp_static_find(cls0, tok);
                    if (fn->a.cppvis >= TPP_VIS_PRIVATE &&
                        cur_class_sym != owner &&
                        !(fn->a.cppvis == TPP_VIS_PROTECTED && tpp_is_derived(owner, cur_class_sym)))
                        tcc_error("member '%s' is %s in '%s'",
                                  get_tok_str(tok, NULL),
                                  fn->a.cppvis == TPP_VIS_PRIVATE ? "private" : "protected",
                                  tpp_class_name(owner));
                    if (mst && mst->is_method) {
                        /* static method called through an instance */
                        next(); /* consume method name */
                        vpop();
                        vset(&fn->type, fn->r, fn->sc.c);
                        vtop->sym = fn;
                        if (fn->r & VT_SYM)
                            vtop->c.i = 0;
                        continue;
                    }
                    next(); /* consume method name */""")

# ---- 3) decl0: qualified definitions ----
old = """            type_decl(&type, &ad, &v, TYPE_DIRECT);
#if 0"""
assert src.count(old) == 1
src = src.replace(old, """            type_decl(&type, &ad, &v, TYPE_DIRECT);
            if (tpp_decl_qual_tok) {
                /* T++: qualified definition `void S::f(){}` / `int S::n = 5;` */
                int q = tpp_decl_qual_tok;
                Sym *qcls;
                TppStatic *st;
                tpp_decl_qual_tok = 0;
                qcls = tpp_class_by_name_tok(q);
                if (!qcls)
                    tcc_error("T++ v1: '%s' is not a class/struct", get_tok_str(q, NULL));
                if ((type.t & VT_BTYPE) == VT_FUNC) {
                    st = tpp_static_find(qcls, v);
                    if (st && st->is_method)
                        tpp_meth_is_static = 1;
                    tpp_compile_method(qcls, &type, v);
                    tpp_meth_is_static = 0;
                    continue;
                }
                st = tpp_static_find(qcls, v);
                if (!st)
                    tcc_error("T++ v1: static member '%s' not declared in '%s'",
                              get_tok_str(v, NULL), tpp_class_name(qcls));
                v = tpp_mangled_tok_of(qcls, v, 0);
            }
#if 0""")

# ---- 4) do not overwrite visibility on out-of-class definitions ----
old = """    fn = external_global_sym(mtok, &ftype, 0);
    fn->a.cppvis = vis_m;"""
assert src.count(old) == 1
src = src.replace(old, """    fn = external_global_sym(mtok, &ftype, 0);
    if (!fn->a.cppvis)
        fn->a.cppvis = vis_m;""")

open('tccgen.c','w').write(src)
print("A6 in")
