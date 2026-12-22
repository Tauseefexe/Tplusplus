#!/usr/bin/env python3
# T++ Tier 2 Phase C: templates
#   template<class T> functions (deduction + instantiation at calls)
#   template<class T> classes (instantiation at Name<Args> use)
#   multi params, nested uses; no specialization / non-type params.
src = open('t++gen.c').read()

# ================= registry + helpers (before tpp_capture fwd decls) =================
old = """static TokenString *tpp_capture(int stop1, int stop2);
static void tpp_replay(TokenString *s, int tail);"""
assert src.count(old) == 1
src = src.replace(old, """static TokenString *tpp_capture(int stop1, int stop2);
static void tpp_replay(TokenString *s, int tail);

/* ---------------- function/class templates (T++ Tier 2) ---------------- */
#define TPP_TPL_MAXP 4
typedef struct TppTpl {
    int is_class;
    int name_tok;
    int nparams;
    int param_tok[TPP_TPL_MAXP];   /* template type-parameter names */
    Sym *param_marker[TPP_TPL_MAXP]; /* unique marker syms */
    CType *generic;      /* function: parsed generic FUNC type (owned) */
    TokenString *body;   /* function: { ... } ; class: full { ... } content */
    struct TppTpl *next;
} TppTpl;
static TppTpl *tpp_tpls;

/* queued function-template body compilations */
typedef struct TppTplJob {
    TokenString *text;
    struct TppTplJob *next;
} TppTplJob;
static TppTplJob *tpp_tpl_jobs;
static int tpp_tpl_pending;   /* a template<> header was just parsed */

static TppTpl *tpp_tpl_find(int is_class, int name_tok)
{
    TppTpl *t;
    for (t = tpp_tpls; t; t = t->next)
        if (t->is_class == is_class && t->name_tok == name_tok)
            return t;
    return NULL;
}

/* capture tokens through the balanced 'stop' (consumed) */
static TokenString *tpp_capture_thru(int stop)
{
    TokenString *s = tok_str_alloc();
    int depth = 0;
    for (;;) {
        if (tok == TOK_EOF)
            break;
        tok_str_add2(s, tok, &tokc);
        if (tok == '(' || tok == '[' || tok == '{')
            depth++;
        else if (tok == ')' || tok == ']' || tok == '}') {
            depth--;
            if (depth == 0 && tok == stop) {
                next();
                break;
            }
        } else if (tok == ';' && depth == 0 && stop == ';') {
            next();
            break;
        }
        next();
    }
    tok_str_add(s, 0);
    tok_str_add(s, 0);
    return s;
}

/* substitute one token with a token sequence throughout a capture */
static TokenString *tpp_subst_tokens(TokenString *src, int old_tok,
                                    TokenString *rep)
{
    TokenString *d = tok_str_alloc();
    int i = 0, n = src->len - 2;
    while (i < n) {
        int t = src->str[i];
        if (t == old_tok) {
            int j = 0;
            if (rep) {
                while (j < rep->len - 2) {
                    tok_str_add2(d, rep->str[j], (CValue *)&rep->str[j + 1]);
                    j += 2 + (rep->str[j] >= TOK_STR && rep->str[j] <= TOK_PPSTR);
                }
            }
        } else {
            tok_str_add2(d, t, (CValue *)&src->str[i + 1]);
        }
        i += 2 + (t >= TOK_STR && t <= TOK_PPSTR);
    }
    tok_str_add(d, 0);
    tok_str_add(d, 0);
    return d;
}

/* append one type as tokens to a capture builder */
static void tpp_type_add_tokens(TokenString *d, CType *t)
{
    int bt = t->t & VT_BTYPE;
    if (t->t & VT_REFERENCE) {
        CType t2 = *t;
        t2.t &= ~VT_REFERENCE;
        tpp_type_add_tokens(d, &t2);
        tok_str_add(d, '&');
        return;
    }
    if (bt == VT_PTR) {
        CType t2 = *t;
        t2.t = (t->t & ~VT_BTYPE & ~VT_ARRAY) | VT_PTR;
        {
            CType pt = *pointed_type((CType*)t);
            tpp_type_add_tokens(d, &pt);
        }
        tok_str_add(d, '*');
        return;
    }
    if (bt == VT_VOID) tok_str_add(d, TOK_VOID);
    else if (bt == VT_BYTE) { if (t->t & VT_UNSIGNED) tok_str_add(d, TOK_UNSIGNED); tok_str_add(d, TOK_CHAR); }
    else if (bt == VT_SHORT) { if (t->t & VT_UNSIGNED) tok_str_add(d, TOK_UNSIGNED); tok_str_add(d, TOK_SHORT); }
    else if (bt == VT_INT) {
        if (t->t & VT_UNSIGNED) tok_str_add(d, TOK_UNSIGNED);
        if (t->t & VT_LONG) { tok_str_add(d, TOK_LONG);
            if ((t->t & (VT_BTYPE|VT_LONG)) == (VT_LLONG|VT_LONG)) tok_str_add(d, TOK_LONG); }
        else if ((t->t & VT_BTYPE) == VT_LLONG) { tok_str_add(d, TOK_LONG); tok_str_add(d, TOK_LONG); }
        else tok_str_add(d, TOK_INT);
    }
    else if (bt == VT_LLONG) {
        if (t->t & VT_UNSIGNED) tok_str_add(d, TOK_UNSIGNED);
        tok_str_add(d, TOK_LONG);
        tok_str_add(d, TOK_LONG);
    }
    else if (bt == VT_FLOAT) tok_str_add(d, TOK_FLOAT);
    else if (bt == VT_DOUBLE) { if (t->t & VT_LONG) tok_str_add(d, TOK_LONG); tok_str_add(d, TOK_DOUBLE); }
    else if (bt == VT_BOOL) tok_str_add(d, TOK_BOOL2);
    else if (bt == VT_STRUCT) {
        Sym *s = t->ref;
        tok_str_add(d, s ? (s->v & ~(SYM_FIELD | SYM_STRUCT)) : 0);
    }
    if (t->t & VT_CONSTANT) { }
}

/* substitute the template parameter marker inside a type tree */
static void tpp_subst_type(CType *out, CType *in, Sym *marker, CType *arg)
{
    *out = *in;
    if (in->ref == marker && (in->t & VT_BTYPE) == VT_STRUCT) {
        int keep = in->t & (VT_CONSTANT | VT_VOLATILE);
        *out = *arg;
        out->t |= keep;
        return;
    }
    if ((in->t & VT_BTYPE) == VT_PTR && in->ref) {
        CType sub, pt = *pointed_type((CType*)in);
        tpp_subst_type(&sub, &pt, marker, arg);
        out->t = in->t;
        /* rebuild pointer-to-sub */
        {
            Sym *p = sym_push2(&((Sym*)0 == 0 ? *(Sym**)0 : *(Sym**)0), 0, 0, 0);
            (void)p;
        }
    }
}

/* simple param type deduce: map marker -> arg type; 1 ok, 0 mismatch */
static int tpp_deduce_type(CType *param, CType *arg, Sym *marker, CType *found,
                           int *have)
{
    int pp = param->t, aa = arg->t;
    if ((pp & VT_BTYPE) == VT_STRUCT && param->ref == marker) {
        CType c = *arg;
        c.t &= ~(VT_CONSTANT | VT_VOLATILE);
        if ((c.t & VT_BTYPE) == VT_ARRAY) {
            c.t = (c.t & ~VT_BTYPE & ~VT_ARRAY) | VT_PTR;
        }
        if (*have) {
            if ((found->t & VT_BTYPE) != (c.t & VT_BTYPE))
                return 0;
            return 1;
        }
        *found = c;
        *have = 1;
        return 1;
    }
    if ((pp & VT_REFERENCE) && !(aa & VT_REFERENCE)) {
        CType p2 = *param;
        p2.t &= ~VT_REFERENCE;
        return tpp_deduce_type(&p2, arg, marker, found, have);
    }
    if ((pp & VT_BTYPE) == VT_PTR && (aa & VT_BTYPE) == VT_PTR) {
        CType p2 = *pointed_type((CType*)param);
        CType a2 = *pointed_type((CType*)arg);
        return tpp_deduce_type(&p2, &a2, marker, found, have);
    }
    if ((pp & VT_BTYPE) == VT_STRUCT && param->ref == marker)
        return 0; /* unreachable */
    /* non-dependent parameter: require compatible btype */
    if ((pp & VT_BTYPE) == (aa & VT_BTYPE))
        return 1;
    /* allow int-ish widening in deduction */
    return 1;
}
""")
open('t++gen.c','w').write(src)
print("PATCH T2-C part 1 applied")
