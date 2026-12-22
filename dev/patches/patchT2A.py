#!/usr/bin/env python3
# T++ Tier 2 Phase A: namespaces
src = open('t++gen.c').read()
tok = open('t++tok.h').read()

# ---- keywords ----
old = 'DEF(TOK_EXPLICIT, "explicit")\n'
if tok.count('TOK_NAMESPACE') == 0:
  tok = tok.replace(old, old +
    'DEF(TOK_NAMESPACE, "namespace")\n'
    'DEF(TOK_TEMPLATE, "template")\n'
    'DEF(TOK_TRY, "try")\n'
    'DEF(TOK_CATCH, "catch")\n'
    'DEF(TOK_TYPEID, "typeid")\n'
    'DEF(TOK_OPERATOR, "operator")\n')
open('t++tok.h','w').write(tok)

# ---- namespace registry + key interning (before sym_push2) ----
old = "ST_FUNC Sym *sym_push2(Sym **ps, int v, int t, int c)\n"
assert src.count(old) == 1
src = src.replace(old, """/* ---------------- namespaces (T++ Tier 2) ---------------- */
typedef struct TppNs {
    struct TppNs *parent;
    int name_tok;
} TppNs;
static TppNs *tpp_cur_ns;
static TppNs tpp_ns_pool[256];
static int tpp_nb_ns;
static TppNs *tpp_using_ns[64];
static int tpp_nb_using_ns;
static int tpp_alias_tok[64];
static Sym *tpp_alias_sym[64];
static int tpp_nb_alias;
static TppNs *tpp_ns_alias_to[64];
static int tpp_ns_alias_tok[64];
static int tpp_nb_ns_alias;
static int tpp_ns_body_depth;

static TppNs *tpp_ns_by_name(int name_tok)
{
    int i;
    TppNs *anon = NULL;
    for (i = 0; i < tpp_nb_ns_alias; i++)
        if (tpp_ns_alias_tok[i] == name_tok)
            return tpp_ns_alias_to[i];
    for (i = 0; i < tpp_nb_ns; i++) {
        if (tpp_ns_pool[i].name_tok != name_tok)
            continue;
        if (!tpp_ns_pool[i].parent)
            return &tpp_ns_pool[i];
        if (!anon)
            anon = &tpp_ns_pool[i];
    }
    return anon;
}

static TppNs *tpp_ns_child(TppNs *p, int name_tok)
{
    int i;
    for (i = 0; i < tpp_nb_ns; i++)
        if (tpp_ns_pool[i].name_tok == name_tok && tpp_ns_pool[i].parent == p)
            return &tpp_ns_pool[i];
    return NULL;
}

/* qualified key token for name 'v' inside namespace 'ns'; SYM_STRUCT preserved */
static int tpp_ns_key_in(TppNs *ns, int v)
{
    char buf[512];
    int pos = 0, parts[32], np = 0, i, r;
    TppNs *p;
    for (p = ns; p && p->name_tok && np < 32; p = p->parent)
        parts[np++] = p->name_tok;
    buf[0] = 0;
    for (i = np - 1; i >= 0; i--) {
        const char *s = get_tok_str(parts[i], NULL);
        pos += snprintf(buf + pos, sizeof buf - pos, "%s::", s);
    }
    snprintf(buf + pos, sizeof buf - pos, "%s", get_tok_str(v & ~SYM_STRUCT, NULL));
    r = tok_alloc(buf, strlen(buf))->tok;
    if (v & SYM_STRUCT)
        r |= SYM_STRUCT;
    return r;
}

static int tpp_ns_key_tok(int v)
{
    return tpp_ns_key_in(tpp_cur_ns, v);
}

static int tpp_plain_name_tok(int v)
{
    const char *s = get_tok_str(v & ~SYM_STRUCT, NULL);
    const char *p = strrchr(s, ':');
    return tok_alloc(p ? p + 1 : s, strlen(p ? p + 1 : s))->tok;
}

/* raw chain lookup under namespace chain + using list (no recursion) */
static Sym *tpp_ns_chain_find(int v, int is_struct)
{
    TppNs *ns;
    int i, key;
    Sym *s;
    for (i = 0; i < tpp_nb_alias; i++) {
        if (tpp_alias_tok[i] == v && tpp_alias_sym[i]) {
            s = tpp_alias_sym[i];
            if (is_struct == ((s->v & SYM_STRUCT) != 0))
                return s;
        }
    }
    for (ns = tpp_cur_ns; ns; ns = ns->parent) {
        if (!ns->name_tok)
            break;
        key = tpp_ns_key_in(ns, v);
        if (key >= TOK_IDENT) {
            TokenSym *ts = table_ident[(key & ~SYM_STRUCT) - TOK_IDENT];
            s = is_struct ? ts->sym_struct : ts->sym_identifier;
            if (s)
                return s;
        }
    }
    for (i = 0; i < tpp_nb_using_ns; i++) {
        TppNs *u = tpp_using_ns[i];
        if (!u || !u->name_tok)
            continue;
        key = tpp_ns_key_in(u, v);
        if (key >= TOK_IDENT) {
            TokenSym *ts = table_ident[(key & ~SYM_STRUCT) - TOK_IDENT];
            s = is_struct ? ts->sym_struct : ts->sym_identifier;
            if (s)
                return s;
        }
    }
    return NULL;
}

ST_FUNC Sym *sym_push2(Sym **ps, int v, int t, int c)
""")

# ---- sym_push: namespace-qualify top-level names ----
old = """ST_FUNC Sym *sym_push(int v, CType *type, int r, int c)
{
    Sym *s, **ps;
    TokenSym *ts;

    if (local_stack)
"""
assert src.count(old) == 1
src = src.replace(old, """ST_FUNC Sym *sym_push(int v, CType *type, int r, int c)
{
    Sym *s, **ps;
    TokenSym *ts;

    if (tpp_cur_ns && !local_stack && !cpp_linkage_depth &&
        !(v & SYM_FIELD) && (v & ~SYM_STRUCT) < SYM_FIRST_ANOM)
        v = tpp_ns_key_tok(v);
    if (local_stack)
""")

# ---- tpp_ovl_free_sym: namespace-qualify free function names ----
old = """static Sym *tpp_ovl_free_sym(int v, CType *type, AttributeDef *ad, int r,
                             int is_def)
{
    TppOvl *ov;
    Sym *s;
"""
assert src.count(old) == 1
src = src.replace(old, """static Sym *tpp_ovl_free_sym(int v, CType *type, AttributeDef *ad, int r,
                             int is_def)
{
    TppOvl *ov;
    Sym *s;
    if (tpp_cur_ns && !local_stack && !cpp_linkage_depth &&
        !(v & SYM_FIELD) && v < SYM_FIRST_ANOM)
        v = tpp_ns_key_tok(v);
""")

# ---- sym_find / struct_find namespace fallbacks ----
old = """ST_INLN Sym *struct_find(int v)
{
    v -= TOK_IDENT;
    if ((unsigned)v >= (unsigned)(tok_ident - TOK_IDENT))
        return NULL;
    return table_ident[v]->sym_struct;
}"""
assert src.count(old) == 1
src = src.replace(old, """ST_INLN Sym *struct_find(int v)
{
    Sym *s;
    int v0 = v;
    v -= TOK_IDENT;
    if ((unsigned)v >= (unsigned)(tok_ident - TOK_IDENT))
        return NULL;
    s = table_ident[v]->sym_struct;
    if (tpp_cur_ns && (!s || s->sc.sym_scope == 0)) {
        Sym *t = tpp_ns_chain_find(v0 & ~SYM_STRUCT, 1);
        if (t)
            return t;
    }
    return s;
}""")

old = """ST_INLN Sym *sym_find(int v)
{
    v -= TOK_IDENT;
    if ((unsigned)v >= (unsigned)(tok_ident - TOK_IDENT))
        return NULL;
    return table_ident[v]->sym_identifier;
}"""
assert src.count(old) == 1
src = src.replace(old, """ST_INLN Sym *sym_find(int v)
{
    Sym *s;
    int v0 = v;
    v -= TOK_IDENT;
    if ((unsigned)v >= (unsigned)(tok_ident - TOK_IDENT))
        return NULL;
    s = table_ident[v]->sym_identifier;
    if (tpp_cur_ns && (!s || s->sc.sym_scope == 0)) {
        Sym *t = tpp_ns_chain_find(v0 & ~SYM_STRUCT, 0);
        if (t)
            return t;
    }
    return s;
}""")

# ---- tpp_class_by_name_tok: namespace-aware ----
old = """static Sym *tpp_class_by_name_tok(int name_tok)
{
    int i;
    for (i = 0; i < nb_tpp_classes; i++)
        if ((tpp_classes[i]->cls->v & ~(SYM_FIELD|SYM_STRUCT)) == name_tok)
            return tpp_classes[i]->cls;
    return NULL;
}"""
assert src.count(old) == 1
src = src.replace(old, """static Sym *tpp_class_by_name_tok(int name_tok)
{
    int i;
    TppNs *ns;
    /* prefer the current namespace chain, then the plain name */
    for (ns = tpp_cur_ns; ns; ns = ns->parent) {
        int key = ns->name_tok ? tpp_ns_key_in(ns, name_tok) : name_tok;
        for (i = 0; i < nb_tpp_classes; i++)
            if ((tpp_classes[i]->cls->v & ~(SYM_FIELD|SYM_STRUCT)) == key)
                return tpp_classes[i]->cls;
    }
    for (i = 0; i < nb_tpp_classes; i++)
        if ((tpp_classes[i]->cls->v & ~(SYM_FIELD|SYM_STRUCT)) == name_tok)
            return tpp_classes[i]->cls;
    return NULL;
}""")

# ---- decl0: namespace / using ----
old = """    while (1) {
        /* T++: extern "C" { ... } linkage specification (native linkage) */
        if (tok == TOK_STR) {"""
assert src.count(old) == 1
src = src.replace(old, """    while (1) {
        /* T++: end of namespace body */
        if (tok == '}' && tpp_ns_body_depth) {
            next();
            return 0;
        }
        /* T++: namespace N { ... } / namespace { ... } */
        if (tok == TOK_NAMESPACE) {
            TppNs *save = tpp_cur_ns;
            next();
            if (tok == '{') {
                /* anonymous namespace: declarations stay global-visible */
                next();
                ++tpp_ns_body_depth;
                while (tok != '}' && tok != TOK_EOF)
                    decl0(VT_CONST, 0, NULL);
                if (tok == '}')
                    next();
                --tpp_ns_body_depth;
                continue;
            }
            if (tok < TOK_IDENT)
                expect("namespace name");
            if (tpp_nb_ns >= 256)
                tpp_error("too many namespaces");
            {
                TppNs *ns = &tpp_ns_pool[tpp_nb_ns++];
                ns->parent = save;
                ns->name_tok = tok;
            }
            tpp_cur_ns = &tpp_ns_pool[tpp_nb_ns - 1];
            next();
            if (tok == '=') {
                /* namespace A = B; */
                TppNs *src_ns;
                next();
                if (tok < TOK_IDENT)
                    expect("namespace name");
                src_ns = tpp_ns_by_name(tok);
                if (!src_ns)
                    tpp_error("unknown namespace '%s'", get_tok_str(tok, NULL));
                if (tpp_nb_ns_alias < 64) {
                    tpp_ns_alias_tok[tpp_nb_ns_alias] =
                        tpp_ns_pool[tpp_nb_ns - 1].name_tok;
                    tpp_ns_alias_to[tpp_nb_ns_alias] = src_ns;
                    ++tpp_nb_ns_alias;
                }
                --tpp_nb_ns;
                tpp_cur_ns = save;
                next();
                skip(';');
                continue;
            }
            skip('{');
            ++tpp_ns_body_depth;
            while (tok != '}' && tok != TOK_EOF)
                decl0(VT_CONST, 0, NULL);
            if (tok == '}')
                next();
            --tpp_ns_body_depth;
            tpp_cur_ns = save;
            continue;
        }
        /* T++: using namespace N; / using N::x; */
        if (tok == TOK_USING) {
            next();
            if (tok == TOK_NAMESPACE) {
                next();
                {
                    TppNs *u = NULL;
                    if (tok < TOK_IDENT)
                        expect("namespace name");
                    u = tpp_ns_by_name(tok);
                    if (!u)
                        tpp_error("unknown namespace '%s'", get_tok_str(tok, NULL));
                    next();
                    while (tok == ':') {
                        TppNs *sub;
                        next();
                        if (tok != ':') {
                            unget_tok(tok);
                            tok = ':';
                            break;
                        }
                        next();
                        if (tok < TOK_IDENT)
                            expect("identifier");
                        sub = tpp_ns_child(u, tok);
                        if (!sub)
                            tpp_error("unknown namespace '%s'", get_tok_str(tok, NULL));
                        u = sub;
                        next();
                    }
                    if (tpp_nb_using_ns < 64)
                        tpp_using_ns[tpp_nb_using_ns++] = u;
                }
                skip(';');
                continue;
            }
            if (tok >= TOK_IDENT) {
                /* using N::x; */
                int q = tok, t2;
                TppNs *qn;
                Sym *s;
                next();
                if (tok != ':')
                    tpp_error("'::' expected in using declaration");
                next();
                if (tok != ':')
                    tpp_error("'::' expected in using declaration");
                next();
                if (tok < TOK_IDENT)
                    expect("identifier");
                t2 = tok;
                next();
                qn = tpp_ns_by_name(q);
                if (!qn)
                    tpp_error("'using' only supports namespace members in T++ v2");
                {
                    int key = tpp_ns_key_in(qn, t2);
                    TokenSym *ts = table_ident[key - TOK_IDENT];
                    s = ts->sym_identifier;
                    if (!s) {
                        key |= SYM_STRUCT;
                        s = table_ident[(key & ~SYM_STRUCT) - TOK_IDENT]->sym_struct;
                    }
                }
                if (!s)
                    tpp_error("'%s' not found in namespace", get_tok_str(t2, NULL));
                if (tpp_nb_alias < 64) {
                    tpp_alias_tok[tpp_nb_alias] = t2;
                    tpp_alias_sym[tpp_nb_alias] = s;
                    ++tpp_nb_alias;
                }
                skip(';');
                continue;
            }
            tpp_error("unsupported using declaration");
        }
        /* T++: extern "C" { ... } linkage specification (native linkage) */
        if (tok == TOK_STR) {""")

# ---- parse_btype: qualified type names `A::S x;` (any scope) ----
old = """        default:
            if (typespec_found)
                goto the_end;
            s = sym_find(tok);
            if (!s) {"""
assert src.count(old) == 1
src = src.replace(old, """        default:
            if (typespec_found)
                goto the_end;
            /* T++: qualified name `A::S` / `A::B::S` in type context */
            if (tok >= TOK_IDENT && tpp_ns_by_name(tok)) {
                int q1 = tok;
                TppNs *qn = tpp_ns_by_name(tok);
                next();
                if (tok != ':') {
                    unget_tok(tok);
                    unget_tok(q1);
                    goto the_end;
                }
                next();
                if (tok != ':') {
                    unget_tok(tok);
                    unget_tok(':');
                    unget_tok(q1);
                    goto the_end;
                }
                {
                    int tk2 = 0;
                    Sym *ts2 = NULL;
                    for (;;) {
                        next();
                        if (tok < TOK_IDENT)
                            expect("identifier after '::'");
                        tk2 = tok;
                        next();
                        {
                            TppNs *sub = tpp_ns_child(qn, tk2);
                            if (tok == ':' && sub) {
                                /* next component follows */
                                qn = sub;
                                next(); /* second ':' */
                                continue;
                            }
                            {
                                int key = tpp_ns_key_in(qn, tk2);
                                TokenSym *ts = table_ident[key - TOK_IDENT];
                                ts2 = ts->sym_identifier;
                                if (!ts2)
                                    ts2 = ts->sym_struct;
                            }
                            break;
                        }
                    }
                    if (ts2 && (ts2->type.t & VT_TYPEDEF)) {
                        t &= ~(VT_BTYPE|VT_LONG);
                        u = t & ~(VT_CONSTANT | VT_VOLATILE), t ^= u;
                        type->t = (ts2->type.t & ~VT_TYPEDEF) | u;
                        type->ref = ts2->type.ref;
                        if (t)
                            parse_btype_qualify(type, t);
                        t = type->t;
                        sym_to_attr(ad, ts2);
                        typespec_found = 1;
                        st = bt = -2;
                        type_found = 1;
                        break;
                    }
                    if (ts2 && (((ts2->type.t & VT_BTYPE) == VT_STRUCT ||
                                (ts2->type.t & VT_BTYPE) == VT_UNION ||
                                IS_ENUM(ts2->type.t)))) {
                        t &= ~(VT_BTYPE|VT_LONG);
                        u = t & ~(VT_CONSTANT | VT_VOLATILE), t ^= u;
                        type->t = (ts2->type.t & ~VT_TYPEDEF) | u;
                        type->ref = ts2;
                        if (t)
                            parse_btype_qualify(type, t);
                        t = type->t;
                        typespec_found = 1;
                        st = bt = -2;
                        type_found = 1;
                        break;
                    }
                    /* not a type: restore tokens and let the caller
                       treat this as an expression */
                    unget_tok(tok);
                    unget_tok(tk2);
                    unget_tok(':');
                    unget_tok(':');
                    unget_tok(q1);
                    goto the_end;
                }
            }
            s = sym_find(tok);
            if (!s) {""")

# ---- unary '::' handler: namespace qualifier ----
old = """            qcls = tpp_class_by_name_tok(q);
            if (!qcls)
                qcls = struct_find(q);
            if (qcls) {"""
assert src.count(old) == 1
src = src.replace(old, """            qcls = tpp_class_by_name_tok(q);
            if (!qcls)
                qcls = struct_find(q);
            if (!qcls && tpp_ns_by_name(q)) {
                /* T++: namespace-qualified name `N::x` / `A::B::x` */
                TppNs *qn = tpp_ns_by_name(q);
                int key = tpp_ns_key_in(qn, t);
                for (;;) {
                    TppNs *sub;
                    if (tok != ':')
                        break;
                    next();
                    if (tok != ':') {
                        unget_tok(tok);
                        tok = ':';
                        break;
                    }
                    next();
                    if (tok < TOK_UIDENT)
                        expect("identifier after '::'");
                    sub = tpp_ns_child(qn, t);
                    t = tok;
                    next();
                    if (sub) {
                        qn = sub;
                        key = tpp_ns_key_in(qn, t);
                        continue;
                    }
                    key = tpp_ns_key_in(qn, t);
                    break;
                }
                {
                    TokenSym *ts = table_ident[(key & ~SYM_STRUCT) - TOK_IDENT];
                    s = ts->sym_identifier;
                    if (!s)
                        s = ts->sym_struct;
                }
                if (!s)
                    tpp_error("'%s' undeclared in namespace", get_tok_str(t, NULL));
                tpp_global_only = 0;
            } else
            if (qcls) {""")

# ---- tpp_mangle_kind: Itanium-style split of A::S ----
old = """static int tpp_mangle_kind(char *buf, int size, const char *cls,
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
}"""
assert src.count(old) == 1
src = src.replace(old, """static int tpp_mangle_kind(char *buf, int size, const char *cls,
                           const char *name, int kind)
{
    /* split A::S into Itanium components: _ZN1A1S...E */
    char comp[512];
    const char *p = cls;
    int pos = 0;
    comp[0] = 0;
    while (*p) {
        const char *e = strstr(p, "::");
        int len = e ? (int)(e - p) : (int)strlen(p);
        pos += snprintf(comp + pos, sizeof comp - pos, "%d%.*s", len, len, p);
        if (!e)
            break;
        p = e + 2;
    }
    if (kind == 1)
        snprintf(buf, size, "_ZN%sC1E", comp);
    else if (kind == 2)
        snprintf(buf, size, "_ZN%sD1E", comp);
    else
        snprintf(buf, size, "_ZN%s%d%sE", comp, (int)strlen(name), name);
    return tok_alloc(buf, strlen(buf))->tok;
}""")

# ---- out-of-class ctor/dtor: plain name compare for ns classes ----
old = """                Sym *qcls = type.ref;
                int dv, cnametok = qcls->v & ~(SYM_FIELD | SYM_STRUCT);"""
assert src.count(old) == 1
src = src.replace(old, """                Sym *qcls = type.ref;
                int dv, cnametok = tpp_plain_name_tok(qcls->v & ~(SYM_FIELD | SYM_STRUCT));""")

open('t++gen.c','w').write(src)
print("PATCH T2-A applied")
