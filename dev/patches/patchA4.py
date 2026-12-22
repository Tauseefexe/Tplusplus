#!/usr/bin/env python3
# T++ PATCH A part 4: compile_method flags (dtor/virtual/const/static/vis),
# qualified lookup in expressions, static access, decl0 qualified definitions.
src = open('t++gen.c').read()

# ---- 1) tpp_compile_method: locals + NULL decl_type (dtor) ----
old = """static void tpp_compile_method(Sym *cls, CType *decl_type, int name_v)
{
    char buf[512];
    int mtok, is_ctor = (name_v == 0);
    CType ftype, this_t;
    Sym *fref = decl_type->ref;
    Sym *dummy = NULL, *this_p, *fn;
    Sym *save_cls;
    CType save_ct;
    int save_im;

    tpp_pre_layout(cls);
    tpp_cls_with_method = cls;
    if (is_ctor) {"""
assert src.count(old) == 1
src = src.replace(old, """static void tpp_compile_method(Sym *cls, CType *decl_type, int name_v)
{
    char buf[512];
    int mtok, is_ctor = (name_v == 0);
    int is_dtor = tpp_meth_is_dtor;
    int virt_m = tpp_meth_is_virtual;
    int const_m = tpp_meth_is_const;
    int static_m = tpp_meth_is_static;
    int vis_m = tpp_meth_vis;
    CType ftype, this_t;
    Sym *fref;
    Sym *dummy = NULL, *dummy2 = NULL, *this_p, *fn;
    Sym *save_cls;
    CType save_ct;
    int save_im;

    tpp_meth_is_dtor = tpp_meth_is_virtual = tpp_meth_is_const = 0;
    tpp_meth_is_static = 0;
    if (decl_type)
        fref = decl_type->ref;
    else
        fref = sym_push2(&dummy2, 0, VT_VOID, 0); /* destructor: void(void) */

    tpp_pre_layout(cls);
    tpp_cls_with_method = cls;
    if (is_dtor) {
        fref->type.t = VT_VOID;
        fref->type.ref = NULL;
    }
    if (is_ctor) {""")

# ---- 2) mangle kind ----
old = """    mtok = tpp_mangle(buf, sizeof buf, tpp_class_name(cls),
                      is_ctor ? "" : get_tok_str(name_v, NULL), is_ctor);"""
assert src.count(old) == 1
src = src.replace(old, """    mtok = tpp_mangle_kind(buf, sizeof buf, tpp_class_name(cls),
                           get_tok_str(name_v, NULL),
                           is_dtor ? 2 : (is_ctor ? 1 : 0));""")

# ---- 3) hidden this: skip for static, const-qualify ----
old = """    /* prepend the hidden 'this' parameter: pointer to class
       (mk_pointer wraps the struct type the way type_decl does) */
    this_t.t = VT_STRUCT;
    this_t.ref = cls;
    mk_pointer(&this_t);
    this_p = sym_push2(&dummy, tpp_get_this_tok() | SYM_FIELD, 0, 0);
    this_p->type = this_t;
    this_p->next = fref->next;
    fref->next = this_p;"""
assert src.count(old) == 1
src = src.replace(old, """    /* prepend the hidden 'this' parameter: pointer to class
       (mk_pointer wraps the struct type the way type_decl does) */
    this_p = NULL;
    if (!static_m) {
        this_t.t = VT_STRUCT;
        this_t.ref = cls;
        mk_pointer(&this_t);
        this_p = sym_push2(&dummy, tpp_get_this_tok() | SYM_FIELD, 0, 0);
        this_p->type = this_t;
        if (const_m)
            this_p->type.t |= VT_CONSTANT;
        this_p->next = fref->next;
        fref->next = this_p;
    }""")

# ---- 4) registration + declaration-only ----
old = """    fn = external_global_sym(mtok, &ftype, 0);

    if (is_ctor) {
        TppClass *reg = tpp_class_get(cls);
        if (reg->ctor)
            tpp_error("constructor already defined");
        reg->ctor = fn;
    }
"""
assert src.count(old) == 1
src = src.replace(old, """    fn = external_global_sym(mtok, &ftype, 0);
    fn->a.cppvis = vis_m;

    if (is_ctor) {
        TppClass *reg = tpp_class_get(cls);
        if (reg->ctor && reg->ctor != fn)
            tpp_error("constructor already defined");
        reg->ctor = fn;
    }
    if (is_dtor) {
        TppClass *reg = tpp_class_get(cls);
        if (reg->dtor && reg->dtor != fn)
            tpp_error("destructor already defined");
        reg->dtor = fn;
    }
    if (static_m) {
        TppStatic *st = tpp_static_add(cls, name_v, &ftype, vis_m, 1);
        st->sym = fn;
    }
    if (virt_m) {
        TppClass *reg = tpp_class_get(cls);
        Sym *oc = reg->base;
        int idx = -1;
        while (oc && idx < 0) {
            TppClass *br = tpp_class_find(oc);
            Sym *m = is_dtor ? (br ? br->dtor : NULL)
                             : tpp_find_method2(oc, name_v, NULL);
            int i2;
            if (br && m) {
                for (i2 = 0; i2 < br->nb_virt; i2++)
                    if (br->virt[i2] == m) { idx = i2; break; }
            }
            oc = br ? br->base : NULL;
        }
        if (idx < 0) idx = reg->nb_virt;
        if (idx >= 64) tpp_error("T++ v1: too many virtual functions");
        reg->virt[idx] = fn;
        if (idx >= reg->nb_virt) reg->nb_virt = idx + 1;
        reg->has_vptr = 1;
    }

    /* declaration without body: `void f();` inside the class */
    if (tok == ';') {
        next();
        return;
    }
""")

open('t++gen.c','w').write(src)
print("A4 part 1 (compile_method) in")
