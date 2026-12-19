#!/usr/bin/env python3
# T++ PATCH A8: fix delete stack accounting, `new T(x)` '(' ambiguity,
# unqualified static member fallback (lazy sym creation).
src = open('tccgen.c').read()

# ---- 1) delete: consume the pointer properly, leave a void value ----
old = """    if (op == TOK_DELETE) {
        CType type;
        int is_arr = 0;
        TppClass *reg;
        Sym *dtor;
        SValue obj;
        next();
        if (tok == '[') {
            is_arr = 1;
            next();
            skip(']');
        }
        unary();
        type = vtop->type;
        if ((type.t & VT_BTYPE) != VT_PTR)
            tcc_error("'delete' needs a pointer");
        obj = *vtop;
        reg = tpp_class_find(pointed_type(&type)->ref);
        dtor = ((pointed_type(&type)->t & VT_BTYPE) == VT_STRUCT && reg)
            ? reg->dtor : NULL;
        if (dtor) {
            if (is_arr)
                tcc_error("'delete[]' of a class with destructor is not supported (no element count)");
            {
                SValue t = obj;
                vsetc(&t.type, t.r, &t.c);
                vtop->sym = t.sym;
            }
            vset(&dtor->type, dtor->r, dtor->sc.c);
            vtop->sym = dtor;
            if (dtor->r & VT_SYM)
                vtop->c.i = 0;
            vswap();
            gfunc_call(1);
            vpop();
        }
        {
            SValue t = obj;
            vsetc(&t.type, t.r, &t.c);
            vtop->sym = t.sym;
        }
        tpp_do_free();
        return;
    }"""
assert src.count(old) == 1
src = src.replace(old, """    if (op == TOK_DELETE) {
        CType type;
        int is_arr = 0;
        TppClass *reg;
        Sym *dtor;
        SValue obj;
        next();
        if (tok == '[') {
            is_arr = 1;
            next();
            skip(']');
        }
        unary();
        type = vtop->type;
        if ((type.t & VT_BTYPE) != VT_PTR)
            tcc_error("'delete' needs a pointer");
        obj = *vtop;
        reg = tpp_class_find(pointed_type(&type)->ref);
        dtor = ((pointed_type(&type)->t & VT_BTYPE) == VT_STRUCT && reg)
            ? reg->dtor : NULL;
        if (dtor) {
            if (is_arr)
                tcc_error("'delete[]' of a class with destructor is not supported (no element count)");
            /* call dtor(obj): stack has [obj] */
            vset(&dtor->type, dtor->r, dtor->sc.c);
            vtop->sym = dtor;
            if (dtor->r & VT_SYM)
                vtop->c.i = 0;
            vswap();
            gfunc_call(1);
            vpop(); /* void result */
        }
        /* free(obj) */
        {
            SValue t = obj;
            vsetc(&t.type, t.r, &t.c);
            vtop->sym = t.sym;
            vtop->r2 = t.r2;
        }
        tpp_do_free();
        /* delete is a void expression: leave a placeholder value */
        vpushi(0);
        vtop->type.t = VT_VOID;
        return;
    }""")

# ---- 2) new: '(' after the type is the initializer, never a declarator ----
old = """        next();
        if (!parse_btype(&type, &ad))
            expect("type");
        type_decl(&type, &ad, &dummy_v, TYPE_ABSTRACT);
        size = type_size(&type, &align);"""
assert src.count(old) == 1
src = src.replace(old, """        next();
        if (!parse_btype(&type, &ad))
            expect("type");
        if (tok != '(')
            type_decl(&type, &ad, &dummy_v, TYPE_ABSTRACT);
        size = type_size(&type, &align);""")

# ---- 3) unqualified static member: create the sym lazily ----
old = """            {
                TppStatic *st = tpp_static_find(cur_class_sym, t);
                if (st && st->sym) {
                    /* unqualified static member of the class */
                    s = st->sym;
                } else {"""
assert src.count(old) == 1
src = src.replace(old, """            {
                TppStatic *st = tpp_static_find(cur_class_sym, t);
                if (st && !st->is_method) {
                    /* unqualified static data member of the class */
                    s = tpp_static_sym(st);
                } else if (st && st->sym) {
                    s = st->sym;
                } else {""")

open('tccgen.c','w').write(src)
print("A8 in")
