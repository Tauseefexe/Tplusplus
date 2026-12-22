#!/usr/bin/env python3
# T++ PATCH C4: vptr/base reserved as hidden members so struct_layout
# (which re-lays fields from 0) keeps offsets consistent everywhere.
src = open('t++gen.c').read()

# ---- remove debug prints ----
old = '                fprintf(stderr, "tpp dbg: local struct r=%x has_init=%d rr=%p\\n", r, has_init, (void*)rr);\n'
assert src.count(old) == 1
src = src.replace(old, '')
old = '    fprintf(stderr, "tpp dbg: default_construct ctor=%p\\n", (void*)ctor);\n'
assert src.count(old) == 1
src = src.replace(old, '')

# ---- TppClass pad flags ----
old = """    int has_vptr; /* class has a vptr */
    Sym *vtable_sym;
} TppClass;"""
assert src.count(old) == 1
src = src.replace(old, """    int has_vptr; /* class has a vptr */
    Sym *vtable_sym;
    int has_vptr_pad;
    int has_base_pad;
} TppClass;""")

old = """        r->nb_virt = 0;
        r->has_vptr = 0;
        r->vtable_sym = NULL;"""
assert src.count(old) == 1
src = src.replace(old, """        r->nb_virt = 0;
        r->has_vptr = 0;
        r->vtable_sym = NULL;
        r->has_vptr_pad = 0;
        r->has_base_pad = 0;""")

# ---- rewrite the reservation block in tpp_pre_layout ----
old = """    {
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
    }"""
assert src.count(old) == 1
src = src.replace(old, """    {
        TppClass *reg = tpp_class_get(cls);
        TppClass *br = reg->base ? tpp_class_find(reg->base) : NULL;
        /* hidden padding member at the front (vptr or base subobject) so
           that struct_layout's own field walk keeps offsets consistent */
        if (reg->base && !reg->has_base_pad) {
            CType pt;
            Sym *pad, *arr;
            int bsz = reg->base->sc.c < 0 ? 0 : reg->base->sc.c;
            if (!br || !br->has_vptr)
                tpp_error("T++ v1: the root class of a class hierarchy must declare the first member function (vptr placement)");
            pt.t = VT_BYTE;
            pt.ref = NULL;
            arr = sym_push(SYM_FIELD, &pt, 0, bsz);
            pt.t |= VT_ARRAY;
            pt.ref = arr;
            pad = sym_push(anon_sym++ | SYM_FIELD, &pt, 0, 0);
            pad->next = cls->next;
            cls->next = pad;
            reg->has_base_pad = 1;
        }
        if (!reg->has_vptr) {
            if (br && br->has_vptr) {
                reg->has_vptr = 1; /* inherited */
            } else if (reg->base) {
                tpp_error("T++ v1: the root class of a class hierarchy must declare the first member function (vptr placement)");
            } else {
                CType pt;
                Sym *pad, *arr;
                pt.t = VT_BYTE;
                pt.ref = NULL;
                arr = sym_push(SYM_FIELD, &pt, 0, PTR_SIZE);
                pt.t |= VT_ARRAY;
                pt.ref = arr;
                pad = sym_push(anon_sym++ | SYM_FIELD, &pt, 0, 0);
                pad->next = cls->next;
                cls->next = pad;
                reg->has_vptr = 1;
                reg->has_vptr_pad = 1;
            }
        }
        /* re-layout: padding member first, then fields after a base */
        for (f = cls->next; f; f = f->next) {
            if (!(f->v & SYM_FIELD))
                continue;
            if (f->type.t & VT_BITFIELD)
                tpp_error("T++ v1: bit-fields not supported in classes with methods");
            size = type_size(&f->type, &align);
            if (size < 0)
                continue;
            if (is_union) {
                f->sc.c = 0;
            } else {
                offset = (c + align - 1) & -align;
                f->sc.c = offset;
                c = offset + size;
            }
        }
        return;
    }""")

open('t++gen.c','w').write(src)
print("C4 in")
