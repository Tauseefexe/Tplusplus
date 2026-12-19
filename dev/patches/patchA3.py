#!/usr/bin/env python3
# T++ PATCH A part 3: member loop features, compile_method flags,
# qualified lookup in expressions, decl0 qualified definitions.
src = open('tccgen.c').read()

# ---- 1) struct_decl: base class parse ----
old = """do_decl:
    type->t = s->type.t;
    type->ref = s;

    if (tok == '{') {"""
assert src.count(old) == 1
src = src.replace(old, """do_decl:
    type->t = s->type.t;
    type->ref = s;

    if (tok == ':') {
        /* T++: single inheritance `class B : public A { ... }` */
        Sym *bs;
        next();
        if (tok == TOK_PUBLIC || tok == TOK_PROTECTED || tok == TOK_PRIVATE)
            next();
        if (tok < TOK_IDENT)
            expect("base class name");
        bs = struct_find(tok);
        if (!bs || bs == s)
            tcc_error("T++ v1: unknown base class '%s'", get_tok_str(tok, NULL));
        tpp_class_get(s)->base = bs;
        next();
    }

    if (tok == '{') {""")

# ---- 2) member loop: access specifiers / virtual / dtor / defaults ----
old = """        } else {
            c = 0;
            while (tok != '}') {
                if (!parse_btype(&btype, &ad1)) {
\t\t    skip(';');
\t\t    continue;
\t\t}"""
assert src.count(old) == 1
src = src.replace(old, """        } else {
            int tpp_cur_vis = tpp_class_kw ? TPP_VIS_PRIVATE : TPP_VIS_PUBLIC;
            int tpp_m_virt = 0;
            tpp_class_kw = 0;
            while (tok != '}') {
                /* T++: access specifiers */
                if (tok == TOK_PUBLIC || tok == TOK_PRIVATE || tok == TOK_PROTECTED) {
                    tpp_cur_vis = tok == TOK_PUBLIC ? TPP_VIS_PUBLIC :
                        (tok == TOK_PRIVATE ? TPP_VIS_PRIVATE : TPP_VIS_PROTECTED);
                    next();
                    skip(':');
                    continue;
                }
                if (tok == TOK_VIRTUAL) {
                    next();
                    tpp_m_virt = 1;
                    continue;
                }
                if (tok == '~') {
                    /* T++: destructor `~S() { ... }` */
                    int dv;
                    next();
                    dv = tok;
                    if (dv != v)
                        tcc_error("T++ v1: destructor name must match the class name");
                    next();
                    skip('(');
                    skip(')');
                    while (tok == TOK_NOEXCEPT || tok == TOK_THROW) {
                        next();
                        if (tok == '(') {
                            int par = 0;
                            do {
                                if (tok == '(') par++;
                                else if (tok == ')') par--;
                                next();
                            } while (par > 0 && tok != TOK_EOF);
                        }
                    }
                    if (tok != '{')
                        tcc_error("T++ v1: destructor needs its body inside the class");
                    tpp_meth_is_dtor = 1;
                    tpp_meth_vis = tpp_cur_vis;
                    tpp_meth_is_virtual = tpp_m_virt;
                    tpp_m_virt = 0;
                    tpp_compile_method(s, NULL, dv);
                    continue;
                }
                if (!parse_btype(&btype, &ad1)) {
\t\t    skip(';');
\t\t    continue;
\t\t}""")

# ---- 3) method branch: static / const / vis ----
old = """                        if ((type1.t & VT_BTYPE) == VT_FUNC) {
                            /* T++: in-class method or constructor */
                            if (v == 0) {
                                tpp_compile_method(s, &type1, 0);
                            } else {
                                if (tok != '{')
                                    tcc_error("T++ v1: member function '%s' needs its body inside the class",
                                              get_tok_str(v, NULL));
                                tpp_compile_method(s, &type1, v);
                            }
                            goto tpp_next_member;
                        }"""
assert src.count(old) == 1
src = src.replace(old, """                        if ((type1.t & VT_BTYPE) == VT_FUNC) {
                            /* T++: in-class method or constructor */
                            int is_static_m = (type1.t & VT_STATIC) != 0;
                            type1.t &= ~VT_STATIC;
                            if (tok == TOK_CONST1 || tok == TOK_CONST2 || tok == TOK_CONST3) {
                                next();
                                tpp_meth_is_const = 1;
                            }
                            if (tok == TOK_NOEXCEPT || tok == TOK_THROW) {
                                next();
                                if (tok == '(') {
                                    int par = 0;
                                    do {
                                        if (tok == '(') par++;
                                        else if (tok == ')') par--;
                                        next();
                                    } while (par > 0 && tok != TOK_EOF);
                                }
                            }
                            tpp_meth_vis = tpp_cur_vis;
                            tpp_meth_is_virtual = tpp_m_virt;
                            tpp_meth_is_static = is_static_m;
                            tpp_m_virt = 0;
                            if (v == 0) {
                                tpp_compile_method(s, &type1, 0);
                            } else {
                                if (tok != '{' && tok != ';')
                                    tcc_error("T++ v1: member function '%s' needs its body inside the class",
                                              get_tok_str(v, NULL));
                                tpp_compile_method(s, &type1, v);
                            }
                            tpp_meth_is_const = 0;
                            tpp_meth_is_static = 0;
                            goto tpp_next_member;
                        }"""
)

# ---- 4) static data members: allow and register ----
old = """                        if (type1.t & VT_STORAGE)
                            tcc_error("invalid type for '%s'", 
                                  get_tok_str(v, NULL));"""
assert src.count(old) == 1
src = src.replace(old, """                        if (type1.t & VT_STORAGE) {
                            if ((type1.t & (VT_STATIC|VT_EXTERN|VT_TYPEDEF)) == VT_STATIC) {
                                /* T++: static data member */
                                TppStatic *st = tpp_static_add(s, v, &type1, tpp_cur_vis, 0);
                                if (tok == '=') {
                                    next();
                                    if (tok != TOK_CINT && tok != TOK_CUINT &&
                                        tok != TOK_CLLONG && tok != TOK_CULLONG &&
                                        tok != TOK_CCHAR)
                                        tcc_error("T++ v1: in-class static initializer must be a constant (use 'int S::n = expr;' otherwise)");
                                    st->cval = tokc.i;
                                    st->has_cval = 1;
                                    next();
                                }
                                if (tok != ';')
                                    expect(";");
                                next();
                                goto tpp_next_member;
                            }
                            tcc_error("invalid type for '%s'", 
                                  get_tok_str(v, NULL));
                        }""")

# ---- 5) stamp visibility on ordinary fields ----
old = """                        ss = sym_push(v | SYM_FIELD, &type1, 0, 0);
                        ss->a = ad1.a;
                        *ps = ss;
                        ps = &ss->next;"""
assert src.count(old) == 1
src = src.replace(old, """                        ss = sym_push(v | SYM_FIELD, &type1, 0, 0);
                        ss->a = ad1.a;
                        ss->a.cppvis = tpp_cur_vis;
                        *ps = ss;
                        ps = &ss->next;""")

open('tccgen.c','w').write(src)
print("A3 struct/member loop in")
