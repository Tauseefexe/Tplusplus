#!/usr/bin/env python3
# T++ PATCH D2: out-of-class constructor/destructor definitions
#   S::S(...){} / S::~S(){} , in-class ~S(); declarations, and
#   declaration->definition reuse for member functions.
src = open('tccgen.c').read()

# ---- 1. allow in-class destructor declarations `~S();` ----
old = """                    if (tok != '{')
                        tcc_error("T++ v1: destructor needs its body inside the class");
                    tpp_meth_is_dtor = 1;"""
assert src.count(old) == 1
src = src.replace(old, """                    if (tok != '{' && tok != ';')
                        tcc_error("T++ v1: destructor needs its body inside the class");
                    tpp_meth_is_dtor = 1;""")

# ---- 2. method same-sig: reuse an earlier declaration, error only when
#         the previous one already has a body ----
old = """        TppOvl *ov = tpp_ovl_get(cls, is_dtor ? -1 : (is_ctor ? 0 : name_v));
        if (tpp_ovl_find_sig(ov, &ftype)) {
            if (is_dtor)
                tcc_error("destructor already defined");
            if (is_ctor)
                tcc_error("constructor already defined");
            tcc_error("member function already defined");
        }
        if (ov->nb == 0) {
            fn = external_global_sym(mtok, &ftype, 0);
        } else {"""
assert src.count(old) == 1
src = src.replace(old, """        TppOvl *ov = tpp_ovl_get(cls, is_dtor ? -1 : (is_ctor ? 0 : name_v));
        Sym *dup = tpp_ovl_find_sig(ov, &ftype);
        if (dup) {
            ElfSym *e = elfsym(dup);
            if (e && e->st_shndx != SHN_UNDEF) {
                if (is_dtor)
                    tcc_error("destructor already defined");
                if (is_ctor)
                    tcc_error("constructor already defined");
                tcc_error("member function already defined");
            }
            fn = dup; /* earlier declaration: this is its definition */
        } else if (ov->nb == 0) {
            fn = external_global_sym(mtok, &ftype, 0);
        } else {""")

# ---- 3. decl0: out-of-class `S::S(...)` / `S::~S(...)` ----
old = """        while (1) { /* iterate thru each declaration */
            type = btype;
"""
assert src.count(old) == 1
src = src.replace(old, """        while (1) { /* iterate thru each declaration */
            type = btype;
            /* T++: out-of-class constructor/destructor:
               `S::S(...){}` / `S::~S(){}` (no return type) */
            if (tok == ':' && (type.t & VT_BTYPE) == VT_STRUCT && type.ref &&
                tpp_class_find(type.ref) && !(type.t & VT_TYPEDEF)) {
                Sym *qcls = type.ref;
                int dv, cnametok = qcls->v & ~(SYM_FIELD | SYM_STRUCT);
                next(); /* first ':' */
                if (tok != ':')
                    tcc_error("'::' expected");
                next(); /* second ':' */
                if (tok == '~') {
                    next();
                    dv = tok;
                    if (dv != cnametok)
                        tcc_error("destructor name must match the class name");
                    next();
                    skip('(');
                    skip(')');
                    skip_exception_spec();
                    tpp_meth_is_dtor = 1;
                    tpp_meth_vis = TPP_VIS_PUBLIC;
                    tpp_compile_method(qcls, NULL, dv);
                    tpp_meth_is_dtor = 0;
                    break;
                }
                {
                    /* constructor: declarator `S(...)` with return type S */
                    int v2 = 0;
                    type_decl(&type, &ad, &v2, TYPE_DIRECT);
                    if (v2 != cnametok)
                        tcc_error("constructor name must match the class name");
                    skip_exception_spec();
                    tpp_meth_vis = TPP_VIS_PUBLIC;
                    tpp_compile_method(qcls, &type, 0);
                    break;
                }
            }
"""
)

open('tccgen.c', 'w').write(src)
print("PATCH D2 applied")
