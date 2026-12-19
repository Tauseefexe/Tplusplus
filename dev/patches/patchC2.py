#!/usr/bin/env python3
# T++ PATCH C1 part 2: vtable emission at class close, ctor vptr init,
# virtual dispatch at call sites.
src = open('tccgen.c').read()

# ---- 4) class close: min size + vtable emission ----
old = """            skip('}');
	    parse_attribute(&ad);
	    struct_layout(type, &ad);
        }
    }
}"""
assert src.count(old) == 1
src = src.replace(old, """            skip('}');
	    parse_attribute(&ad);
	    struct_layout(type, &ad);
            /* T++: vtable + minimum size for the vptr */
            if (s->type.t == VT_STRUCT && tpp_class_find(s)) {
                TppClass *reg = tpp_class_get(s);
                if (reg->has_vptr) {
                    if (s->sc.c < PTR_SIZE)
                        s->sc.c = PTR_SIZE;
                    reg->vtable_sym = tpp_emit_vtable(s);
                }
            }
        }
    }
}""")

# ---- 5) ctor context for vptr init ----
old = """    gen_function(fn);
    tpp_cur_inits = NULL;
    cur_class_sym = save_cls;"""
assert src.count(old) == 1
src = src.replace(old, """    tpp_in_ctor = is_ctor;
    tpp_ctor_cls = cls;
    gen_function(fn);
    tpp_in_ctor = 0;
    tpp_ctor_cls = NULL;
    tpp_cur_inits = NULL;
    cur_class_sym = save_cls;""")

# ---- 6) gen_function hook: vptr init after init list ----
old = """    tpp_fn_dtor_mark = nb_tpp_dtor_objs;
    tpp_emit_init_list();"""
assert src.count(old) == 1
src = src.replace(old, """    tpp_fn_dtor_mark = nb_tpp_dtor_objs;
    tpp_emit_init_list();
    tpp_vptr_init();""")

# ---- 7) virtual dispatch: postfix method calls ----
old = """                if (fn) {
                    TppStatic *mst = tpp_static_find(cls0, tok);
                    if (fn->a.cppvis >= TPP_VIS_PRIVATE &&
                        cur_class_sym != owner &&
                        !(fn->a.cppvis == TPP_VIS_PROTECTED && tpp_is_derived(owner, cur_class_sym)))
                        tcc_error("member '%s' is %s in '%s'",
                                  get_tok_str(tok, NULL),
                                  fn->a.cppvis == TPP_VIS_PRIVATE ? "private" : "protected",
                                  tpp_class_name(owner));
                    if (mst && mst->is_method) {"""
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
                    if (mst && mst->is_method) {""")  # no-op keep

# replace the static-dispatch tail of the postfix method call with dispatch logic
old = """                    next(); /* consume method name */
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
                tcc_error("field not found: %s",  get_tok_str(tok & ~SYM_FIELD, &tokc));"""
assert src.count(old) == 1
src = src.replace(old, """                    next(); /* consume method name */
                    {
                        int vidx = tpp_virt_index(owner, fn);
                        if (vidx >= 0) {
                            /* dynamic dispatch: fn-ptr = *( *(obj+0) + vidx*PTR ) */
                            SValue obj = *vtop;
                            /* turn the object address into char* and load the vptr */
                            vtop->type = char_pointer_type;
                            vpushi(0);
                            gen_op('+');
                            indir();
                            vpushi(vidx * PTR_SIZE);
                            gen_op('+');
                            indir();
                            vtop->type = fn->type;
                            vtop->r &= ~VT_LVAL;
                            /* push the object as 'this' */
                            {
                                CType ct = char_pointer_type;
                                SValue t = obj;
                                vsetc(&ct, t.r, &t.c);
                                vtop->sym = t.sym;
                                vtop->r2 = t.r2;
                            }
                            tpp_do_call(fn);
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
                tcc_error("field not found: %s",  get_tok_str(tok & ~SYM_FIELD, &tokc));""")

open('tccgen.c','w').write(src)
print("C1 part 2 in")
