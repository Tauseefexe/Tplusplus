#!/usr/bin/env python3
# T++ PATCH A part 2: class machinery (access specifiers, static members,
# const methods, virtual parse, destructors, qualified lookup, vis checks)
src = open('tccgen.c').read()

# ---- 1) tpp_mangle: kind 0=method 1=ctor 2=dtor ----
old = """/* C++-style mangle: _ZN<len>Class<len>nameE ; ctor: _ZN<len>ClassC1E */
static int tpp_mangle(char *buf, int size, const char *cls,
                      const char *name, int is_ctor)
{
    if (is_ctor)
        snprintf(buf, size, "_ZN%d%sC1E", (int)strlen(cls), cls);
    else
        snprintf(buf, size, "_ZN%d%s%d%sE", (int)strlen(cls), cls,
                 (int)strlen(name), name);
    return tok_alloc(buf, strlen(buf))->tok;
}"""
assert src.count(old) == 1
src = src.replace(old, """/* C++-style mangle: _ZN<len>Class<len>nameE ; ctor: _ZN<len>ClassC1E ;
   dtor: _ZN<len>ClassD1E ; static member data uses the method form */
static int tpp_mangle_kind(char *buf, int size, const char *cls,
                           const char *name, int kind)
{
    if (kind == 1)
        snprintf(buf, size, "_ZN%d%sC1E", (int)strlen(cls), cls);
    else if (kind == 2)
        snprintf(buf, size, "_ZN%d%sD1E", (int)strlen(cls), cls);
    else
        snprintf(buf, size, "_ZN%d%s%d%sE", (int)strlen(cls), cls,
                 (int)strlen(name), name);
    return tok_alloc(buf, strlen(buf))->tok;
}

static int tpp_mangle(char *buf, int size, const char *cls,
                      const char *name, int is_ctor)
{
    return tpp_mangle_kind(buf, size, cls, name, is_ctor);
}""")

# ---- 2) tpp_find_method: base-chain walk + owner out-param ----
old = """/* find the FUNC sym of method 'name_tok' of class struct sym 'cls' */
static Sym *tpp_find_method(Sym *cls, int name_tok)
{
    char buf[512];
    int mtok;
    if (!cls)
        return NULL;
    mtok = tpp_mangle(buf, sizeof buf, tpp_class_name(cls),
                      get_tok_str(name_tok, NULL), 0);
    return sym_find(mtok);
}"""
assert src.count(old) == 1
src = src.replace(old, """/* find the FUNC sym of method 'name_tok' of class struct sym 'cls',
   searching the base-class chain; *owner_clsp (may be NULL) receives the
   class that defines it */
static Sym *tpp_find_method2(Sym *cls, int name_tok, Sym **owner_clsp)
{
    char buf[512];
    int mtok;
    Sym *o;
    TppClass *r;
    for (o = cls; o; ) {
        r = tpp_class_find(o);
        mtok = tpp_mangle(buf, sizeof buf, tpp_class_name(o),
                          get_tok_str(name_tok, NULL), 0);
        {
            Sym *fn = sym_find(mtok);
            if (fn) {
                if (owner_clsp)
                    *owner_clsp = o;
                return fn;
            }
        }
        if (!r)
            break;
        o = r->base;
    }
    return NULL;
}

static Sym *tpp_find_method(Sym *cls, int name_tok)
{
    return tpp_find_method2(cls, name_tok, NULL);
}""")

# ---- 3) support block: globals, static-member registry, vis checks ----
old = "/* ==================== T++ everyday C++ support ==================== */"
assert src.count(old) == 1
src = src.replace(old, """/* ==================== T++ everyday C++ support ==================== */

/* parse-state flags */
static int tpp_class_kw;        /* 'class' vs 'struct' default visibility */
static int tpp_decl_qual_tok;   /* declarator qualifier name (int S::n) */
static int tpp_meth_is_dtor;
static int tpp_meth_is_virtual;
static int tpp_meth_is_const;
static int tpp_meth_is_static;
static int tpp_meth_vis;

/* visibility values stored in SymAttr.cppvis */
#define TPP_VIS_DEFAULT   0
#define TPP_VIS_PUBLIC    1
#define TPP_VIS_PRIVATE   2
#define TPP_VIS_PROTECTED 3

/* static data members and static member functions */
typedef struct TppStatic {
    Sym *cls;
    int name;           /* member name token */
    CType type;
    int vis;
    int is_method;      /* static member function */
    long long cval;     /* constant initializer value, if any */
    int has_cval;
    Sym *sym;           /* lazily created global sym */
    struct TppStatic *next;
} TppStatic;

static TppStatic *tpp_statics;

static TppStatic *tpp_static_find(Sym *cls, int name)
{
    TppStatic *p;
    for (p = tpp_statics; p; p = p->next)
        if (p->cls == cls && p->name == name)
            return p;
    return NULL;
}

static TppStatic *tpp_static_add(Sym *cls, int name, CType *type, int vis,
                                 int is_method)
{
    TppStatic *p = tpp_static_find(cls, name);
    if (!p) {
        p = (TppStatic*)tcc_mallocz(sizeof(TppStatic));
        p->cls = cls;
        p->name = name;
        p->type = *type;
        p->vis = vis;
        p->is_method = is_method;
        p->next = tpp_statics;
        tpp_statics = p;
    }
    return p;
}

/* global sym for a static member (mangled name) */
static Sym *tpp_static_sym(TppStatic *st)
{
    char buf[512];
    int mtok;
    if (!st->sym) {
        mtok = tpp_mangle(buf, sizeof buf, tpp_class_name(st->cls),
                          get_tok_str(st->name, NULL), 0);
        st->sym = external_global_sym(mtok, &st->type, 0);
    }
    return st->sym;
}

static int tpp_mangled_tok_of(Sym *cls, int name, int kind)
{
    char buf[512];
    return tpp_mangle_kind(buf, sizeof buf, tpp_class_name(cls),
                           get_tok_str(name, NULL), kind);
}

/* is 'sub' the class 'super' or derived from it? */
static int tpp_is_derived(Sym *super, Sym *sub)
{
    TppClass *r;
    for (; sub; sub = r ? r->base : NULL) {
        if (sub == super)
            return 1;
        r = tpp_class_find(sub);
        if (!r)
            break;
    }
    return 0;
}

/* access check for a member reached from cur_class_sym */
static void tpp_check_vis(Sym *member, Sym *owner, const char *what)
{
    int vis = member->a.cppvis;
    if (vis < TPP_VIS_PRIVATE)
        return;
    if (cur_class_sym == owner)
        return;
    if (vis == TPP_VIS_PROTECTED && tpp_is_derived(owner, cur_class_sym))
        return;
    tcc_error("%s '%s' is %s in '%s'", what,
              get_tok_str(member->v & ~(SYM_FIELD|SYM_STRUCT), NULL),
              vis == TPP_VIS_PRIVATE ? "private" : "protected",
              tpp_class_name(owner));
}

static Sym *tpp_class_by_name_tok(int name_tok)
{
    int i;
    for (i = 0; i < nb_tpp_classes; i++)
        if ((tpp_classes[i]->cls->v & ~(SYM_FIELD|SYM_STRUCT)) == name_tok)
            return tpp_classes[i]->cls;
    return NULL;
}""")

open('tccgen.c','w').write(src)
print("A2 core support in")
