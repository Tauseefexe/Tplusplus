#!/usr/bin/env python3
# T++ PATCH C3: complete default construction (locals, new, members, bases).
src = open('tccgen.c').read()

# ---- 0) shared helper: set vptr / call default ctor on an object ----
old = "/* set this->vptr = vtable of the class being constructed */"
assert src.count(old) == 1
src = src.replace(old, """/* set the vptr of an object (address pushed as char*) */
static void tpp_set_vptr_value(Sym *cls)
{
    TppClass *reg = tpp_class_find(cls);
    Sym *vt;
    if (!reg || !reg->has_vptr)
        return;
    vt = reg->vtable_sym;
    if (!vt)
        return;
    /* vtop holds the object address (any pointer type) */
    vtop->type = char_pointer_type;
    vpushi(0);
    gen_op('+');
    vtop->type = char_pointer_type;
    vtop->r |= lvalue_type(vtop->type.t);
    vset(&vt->type, vt->r, vt->sc.c);
    vtop->sym = vt;
    if (vt->r & VT_SYM)
        vtop->c.i = 0;
    vtop->type = char_pointer_type;
    gen_assign_cast(&char_pointer_type);
    vstore();
    vpop();
}

/* default-construct an object whose address is in 'obj' (a Sym):
   call its class's default ctor, or just set the vptr */
static void tpp_default_construct(Sym *obj, Sym *cls)
{
    TppClass *reg = tpp_class_find(cls);
    Sym *ctor;
    if (!reg)
        return;
    ctor = reg->ctor;
    if (ctor) {
        vset(&obj->type, obj->r, obj->sc.c);
        vtop->sym = obj;
        if (obj->r & VT_SYM)
            vtop->c.i = 0;
        gaddrof();
        vset(&ctor->type, ctor->r, ctor->sc.c);
        vtop->sym = ctor;
        if (ctor->r & VT_SYM)
            vtop->c.i = 0;
        vswap();
        gfunc_call(1);
    } else if (reg->has_vptr) {
        vset(&obj->type, obj->r, obj->sc.c);
        vtop->sym = obj;
        if (obj->r & VT_SYM)
            vtop->c.i = 0;
        gaddrof();
        tpp_set_vptr_value(cls);
    }
}

/* set this->vptr = vtable of the class being constructed */""")

# ---- 1) locals: default construction when no initializer ----
old = """            sym = sym_push(v, type, r, addr);
            sym->a = ad->a;
            /* T++: register for automatic destruction */
            if ((type->t & VT_BTYPE) == VT_STRUCT && type->ref) {
                TppClass *rr = tpp_class_find(type->ref);
                if (rr && rr->dtor)
                    tpp_dtor_add(sym);
            }"""
assert src.count(old) == 1
src = src.replace(old, """            sym = sym_push(v, type, r, addr);
            sym->a = ad->a;
            /* T++: default construction + automatic destruction */
            if ((type->t & VT_BTYPE) == VT_STRUCT && type->ref &&
                (r & VT_VALMASK) == VT_LOCAL) {
                TppClass *rr = tpp_class_find(type->ref);
                if (rr) {
                    if (!has_init)
                        tpp_default_construct(sym, type->ref);
                    if (rr->dtor)
                        tpp_dtor_add(sym);
                }
            }""")

# ---- 2) new S without args: call the default ctor ----
old = """        if (!is_arr && tok == '(' && ctor) {"""
assert src.count(old) == 1
src = src.replace(old, """        if (!is_arr && ctor && tok != '(') {
            /* new S -- default construction */
            {
                SValue obj = *vtop;
                vset(&ctor->type, ctor->r, ctor->sc.c);
                vtop->sym = ctor;
                if (ctor->r & VT_SYM)
                    vtop->c.i = 0;
                vswap();
                gfunc_call(1);
                /* restore the pointer as the result */
                {
                    CType ct = ptt;
                    SValue t2 = obj;
                    vsetc(&ct, t2.r, &t2.c);
                    vtop->sym = t2.sym;
                    vtop->r2 = t2.r2;
                }
            }
        } else if (!is_arr && ctor && tok == '(') {""")

open('tccgen.c','w').write(src)
print("C3 part 1 in")
