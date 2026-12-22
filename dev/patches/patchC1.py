#!/usr/bin/env python3
# T++ PATCH C1: vtables + dynamic dispatch for virtual methods.
src = open('t++gen.c').read()

# ---- 1) helpers: virt index, vtable build/emit, vptr init ----
old = "static void tpp_emit_init_list(void)"
assert src.count(old) == 1
src = src.replace(old, """/* index of 'fn' in the class's virtual table, or -1 */
static int tpp_virt_index(Sym *cls, Sym *fn)
{
    TppClass *r = tpp_class_find(cls);
    int i;
    if (!r)
        return -1;
    for (i = 0; i < r->nb_virt; i++)
        if (r->virt[i] == fn)
            return i;
    return -1;
}

/* the finalized function at vtable slot i for class cls */
static Sym *tpp_virt_slot(Sym *cls, int i)
{
    Sym *o;
    for (o = cls; o; ) {
        TppClass *r = tpp_class_find(o);
        if (r && i < r->nb_virt && r->virt[i])
            return r->virt[i];
        o = r ? r->base : NULL;
    }
    return NULL;
}

/* build and emit the vtable for a class; returns its symbol */
static Sym *tpp_emit_vtable(Sym *cls)
{
    char buf[256];
    int i, n = 0;
    Sym *o, *vt_sym, *slots[64];
    Section *sec = data_section;
    unsigned long c;
    CType pt = char_pointer_type;
    /* total slots = max nb_virt along the chain */
    for (o = cls; o; ) {
        TppClass *r = tpp_class_find(o);
        if (r && r->nb_virt > n)
            n = r->nb_virt;
        o = r ? r->base : NULL;
    }
    if (n == 0)
        n = 1; /* vptr only classes still get a table */
    if (n > 64)
        n = 64;
    for (i = 0; i < n; i++)
        slots[i] = tpp_virt_slot(cls, i);
    snprintf(buf, sizeof buf, "_ZTV%d%s", (int)strlen(tpp_class_name(cls)),
             tpp_class_name(cls));
    vt_sym = external_global_sym(tok_alloc(buf, strlen(buf))->tok, &pt, 0);
    c = section_ptr_add(sec, n * PTR_SIZE);
    for (i = 0; i < n; i++) {
        if (slots[i])
            greloc(sec, slots[i], c + i * PTR_SIZE, R_DATA_PTR);
    }
    put_extern_sym(vt_sym, sec, c, n * PTR_SIZE);
    return vt_sym;
}

/* set this->vptr = vtable of the class being constructed */
static int tpp_in_ctor;
static Sym *tpp_ctor_cls;
static void tpp_vptr_init(void)
{
    TppClass *reg;
    Sym *ts, *vt;
    if (!tpp_in_ctor || !tpp_ctor_cls)
        return;
    reg = tpp_class_find(tpp_ctor_cls);
    if (!reg || !reg->has_vptr)
        return;
    vt = reg->vtable_sym;
    if (!vt)
        return;
    ts = sym_find(tpp_get_this_tok());
    if (!ts)
        return;
    /* *(char**)((char*)this + 0) = vt */
    vset(&ts->type, ts->r, ts->sc.c);
    vtop->sym = ts;
    if (ts->r & VT_SYM)
        vtop->c.i = 0;
    indir();
    gaddrof();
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

static void tpp_emit_init_list(void)""")

# ---- 2) TppClass gains vtable_sym ----
old = """    Sym *virt[64]; /* virtual method FUNC syms, vtable order */
    int nb_virt;
    int has_vptr; /* class needs a vptr (self or base has virtuals) */
} TppClass;"""
assert src.count(old) == 1
src = src.replace(old, """    Sym *virt[64]; /* virtual method FUNC syms, vtable order */
    int nb_virt;
    int has_vptr; /* class has a vptr */
    Sym *vtable_sym;
} TppClass;""")

old = """        r->nb_virt = 0;
        r->has_vptr = 0;
        dynarray_add(&tpp_classes, &nb_tpp_classes, r);"""
assert src.count(old) == 1
src = src.replace(old, """        r->nb_virt = 0;
        r->has_vptr = 0;
        r->vtable_sym = NULL;
        dynarray_add(&tpp_classes, &nb_tpp_classes, r);""")

# ---- 3) tpp_pre_layout: vptr reservation + base offset ----
old = """static void tpp_pre_layout(Sym *cls)
{
    Sym *f;
    int c = 0, offset, size, align;
    int is_union = (cls->type.t & VT_BTYPE) == VT_UNION;"""
assert src.count(old) == 1
src = src.replace(old, """static void tpp_pre_layout(Sym *cls)
{
    Sym *f;
    int c = 0, offset, size, align;
    int is_union = (cls->type.t & VT_BTYPE) == VT_UNION;
    {
        TppClass *reg = tpp_class_get(cls);
        TppClass *br = reg->base ? tpp_class_find(reg->base) : NULL;
        /* fields of a derived class start after the base subobject */
        if (reg->base)
            c = reg->base->sc.c < 0 ? 0 : reg->base->sc.c;
        /* reserve the vptr at offset 0 when the first method appears */
        if (!reg->has_vptr) {
            if (br && br->has_vptr) {
                reg->has_vptr = 1; /* inherited */
            } else if (reg->base) {
                tpp_error("T++ v1: the root class of a class hierarchy must declare the first member function (vptr placement)");
            } else {
                struct_add_offset(cls->next, PTR_SIZE);
                c += PTR_SIZE;
                reg->has_vptr = 1;
            }
        }
    }""")

# struct_add_offset is defined after tpp_pre_layout? add forward decl
old = "static void tpp_pre_layout(Sym *cls)"
assert src.count(old) == 1
src = src.replace(old, """static void struct_add_offset(Sym *s, int offset);
static void tpp_pre_layout(Sym *cls)""")

open('t++gen.c','w').write(src)
print("C1 part 1 in")
