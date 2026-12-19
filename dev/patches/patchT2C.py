#!/usr/bin/env python3
# T++ Tier 2 Phase C: templates — registry, substitution, instantiation.
src = open('tccgen.c').read()

# ================= 1. registry + helpers =================
old = """static TokenString *tpp_capture(int stop1, int stop2);
static void tpp_replay(TokenString *s, int tail);"""
assert src.count(old) == 1
src = src.replace(old, """static TokenString *tpp_capture(int stop1, int stop2);
static void tpp_replay(TokenString *s, int tail);

/* ---------------- templates (T++ Tier 2) ---------------- */
#define TPP_TPL_MAXP 4
typedef struct TppTpl {
    int is_class;
    int kind_kw;           /* TOK_STRUCT / TOK_CLASS / TOK_UNION for classes */
    int name_tok;
    int nparams;
    int param_tok[TPP_TPL_MAXP];     /* template type-parameter names */
    Sym *param_marker[TPP_TPL_MAXP]; /* unique marker syms */
    CType *generic;        /* function: parsed generic FUNC type */
    TokenString *hdr;      /* function: `T max(T a, T b)` tokens */
    TokenString *body;     /* `{ ... }` tokens */
    /* simple instantiation cache */
    int nb_inst;
    int inst_tok[8];
    Sym *inst_sym[8];
    struct TppTpl *next;
} TppTpl;
static TppTpl *tpp_tpls;
typedef struct TppTplJob {
    TokenString *text;
    struct TppTplJob *next;
} TppTplJob;
static TppTplJob *tpp_tpl_jobs;
static int tpp_tpl_pending;
static int tpp_tpl_hdr_tok[TPP_TPL_MAXP];
static Sym *tpp_tpl_hdr_marker[TPP_TPL_MAXP];
static int tpp_tpl_hdr_n;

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

/* stride of one stored token in a TokenString buffer */
static int tpp_tok_stride(int *str, int t)
{
    switch (t) {
    case TOK_CINT: case TOK_CUINT: case TOK_CCHAR: case TOK_LCHAR:
    case TOK_CFLOAT: case TOK_LINENUM:
#if LONG_SIZE == 4
    case TOK_CLONG: case TOK_CULONG:
#endif
        return 2;
    case TOK_PPNUM: case TOK_PPSTR: case TOK_STR: case TOK_LSTR:
        return 2 + (str[1] + sizeof(int) - 1) / sizeof(int);
    case TOK_CDOUBLE: case TOK_CLLONG: case TOK_CULLONG:
#if LONG_SIZE == 8
    case TOK_CLONG: case TOK_CULONG:
#endif
        return 3;
#if LDOUBLE_SIZE == 12
    case TOK_CLDOUBLE:
        return 4;
#elif LDOUBLE_SIZE == 16
    case TOK_CLDOUBLE:
        return 5;
#endif
    default:
        return 1;
    }
}

/* copy a TokenString into a fresh builder */
static TokenString *tpp_toks_copy(TokenString *src)
{
    TokenString *d = tok_str_alloc();
    int i = 0, n = src->len - 2;
    while (i < n) {
        int t = src->str[i], st = tpp_tok_stride(&src->str[i], t), k;
        for (k = 0; k < st; k++)
            d->str[d->len + k] = src->str[i + k];
        d->len += st;
        i += st;
    }
    tok_str_add(d, 0);
    tok_str_add(d, 0);
    return d;
}

/* append raw tokens of one capture to a builder */
static void tpp_toks_append(TokenString *d, TokenString *src)
{
    int i = 0, n = src->len - 2;
    while (i < n) {
        int t = src->str[i], st = tpp_tok_stride(&src->str[i], t), k;
        for (k = 0; k < st; k++)
            d->str[d->len + k] = src->str[i + k];
        d->len += st;
        i += st;
    }
}

/* replace one token with a token sequence throughout a capture */
static TokenString *tpp_subst_tokens(TokenString *src, int old_tok,
                                    TokenString *rep)
{
    TokenString *d = tok_str_alloc();
    int i = 0, n = src->len - 2;
    while (i < n) {
        int t = src->str[i], st = tpp_tok_stride(&src->str[i], t), k;
        if (t == old_tok) {
            if (rep)
                tpp_toks_append(d, rep);
        } else {
            for (k = 0; k < st; k++)
                d->str[d->len + k] = src->str[i + k];
            d->len += st;
        }
        i += st;
    }
    tok_str_add(d, 0);
    tok_str_add(d, 0);
    return d;
}

/* append one type as tokens */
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
        CType pt = *pointed_type((CType *)t);
        tpp_type_add_tokens(d, &pt);
        tok_str_add(d, '*');
        return;
    }
    if (bt == VT_VOID)
        tok_str_add(d, TOK_VOID);
    else if (bt == VT_BYTE) {
        if (t->t & VT_UNSIGNED) tok_str_add(d, TOK_UNSIGNED);
        tok_str_add(d, TOK_CHAR);
    } else if (bt == VT_SHORT) {
        if (t->t & VT_UNSIGNED) tok_str_add(d, TOK_UNSIGNED);
        tok_str_add(d, TOK_SHORT);
    } else if (bt == VT_INT) {
        if (t->t & VT_UNSIGNED) tok_str_add(d, TOK_UNSIGNED);
        if (t->t & VT_LONG) tok_str_add(d, TOK_LONG);
        else tok_str_add(d, TOK_INT);
    } else if (bt == VT_LLONG) {
        if (t->t & VT_UNSIGNED) tok_str_add(d, TOK_UNSIGNED);
        tok_str_add(d, TOK_LONG);
        if (t->t & VT_LONG) tok_str_add(d, TOK_LONG);
        else { tok_str_add(d, TOK_LONG); } /* long long */
    } else if (bt == VT_FLOAT)
        tok_str_add(d, TOK_FLOAT);
    else if (bt == VT_DOUBLE) {
        if (t->t & VT_LONG) tok_str_add(d, TOK_LONG);
        tok_str_add(d, TOK_DOUBLE);
    } else if (bt == VT_BOOL)
        tok_str_add(d, TOK_BOOL2);
    else if (bt == VT_STRUCT) {
        Sym *s = t->ref;
        tok_str_add(d, s ? (s->v & ~(SYM_FIELD | SYM_STRUCT)) : 0);
    }
}

/* substitute all template markers inside a type tree */
static void tpp_subst_type2(CType *out, CType *in, int nmark,
                            Sym **markers, CType *args)
{
    int j;
    *out = *in;
    if ((in->t & VT_BTYPE) == VT_STRUCT && in->ref) {
        for (j = 0; j < nmark; j++) {
            if (in->ref == markers[j]) {
                int keep = in->t & (VT_CONSTANT | VT_VOLATILE);
                *out = args[j];
                out->t |= keep;
                return;
            }
        }
        return;
    }
    if (in->t & VT_REFERENCE) {
        CType t2 = *in, sub;
        t2.t &= ~VT_REFERENCE;
        tpp_subst_type2(&sub, &t2, nmark, markers, args);
        sub.t |= VT_REFERENCE;
        *out = sub;
        return;
    }
    if ((in->t & VT_BTYPE) == VT_PTR) {
        CType pt = *pointed_type((CType *)in), sub;
        tpp_subst_type2(&sub, &pt, nmark, markers, args);
        mk_pointer(&sub);
        *out = sub;
    }
}

/* marker-name tokens for one deduced type */
static TokenString *tpp_type_tokens_of(CType *t)
{
    TokenString *d = tok_str_alloc();
    tpp_type_add_tokens(d, t);
    tok_str_add(d, 0);
    tok_str_add(d, 0);
    return d;
}

/* deduce marker types from a generic param type and an arg type */
static int tpp_deduce_type(CType *param, CType *arg, int nmark,
                           Sym **markers, CType *found, int *have)
{
    int j;
    CType p2;
    if ((param->t & VT_BTYPE) == VT_STRUCT && param->ref) {
        for (j = 0; j < nmark; j++) {
            if (param->ref == markers[j]) {
                CType c = *arg;
                c.t &= ~(VT_CONSTANT | VT_VOLATILE);
                if ((c.t & VT_BTYPE) == VT_ARRAY)
                    c.t = (c.t & ~(VT_BTYPE | VT_ARRAY)) | VT_PTR;
                if (have[j]) {
                    if ((found[j].t & VT_BTYPE) != (c.t & VT_BTYPE))
                        return 0;
                    return 1;
                }
                found[j] = c;
                have[j] = 1;
                return 1;
            }
        }
    }
    if ((param->t & VT_REFERENCE) && !(arg->t & VT_REFERENCE)) {
        p2 = *param;
        p2.t &= ~VT_REFERENCE;
        return tpp_deduce_type(&p2, arg, nmark, markers, found, have);
    }
    if ((param->t & VT_BTYPE) == VT_PTR && (arg->t & VT_BTYPE) == VT_PTR) {
        CType pa = *pointed_type((CType *)param);
        CType aa = *pointed_type((CType *)arg);
        return tpp_deduce_type(&pa, &aa, nmark, markers, found, have);
    }
    return 1;
}

static void tpp_tpl_queue(TokenString *text)
{
    TppTplJob *j = tcc_mallocz(sizeof(TppTplJob)), **q = &tpp_tpl_jobs;
    j->text = text;
    while (*q)
        q = &(*q)->next;
    *q = j;
}

/* instantiate one function template for the given concrete arg types */
static Sym *tpp_tpl_instantiate_fn(TppTpl *t, SValue *arg0, int nreal)
{
    CType found[TPP_TPL_MAXP];
    int have[TPP_TPL_MAXP];
    Sym *ps[32], *p, *fn, *fs, *plist = NULL, **pq = &plist;
    int nps = 0, i, j;
    char buf[128], tag[16];
    int nv;
    TppOvl *ov;
    CType rt, ft;

    memset(have, 0, sizeof have);
    for (p = t->generic->ref->next; p && nps < 32; p = p->next)
        ps[nps++] = p;
    if (nreal > nps)
        return NULL;
    for (i = 0; i < nreal; i++) {
        if (!tpp_deduce_type(&ps[i]->type, &arg0[i].type,
                            t->nparams, t->param_marker, found, have))
            return NULL;
    }
    for (j = 0; j < t->nparams; j++)
        if (!have[j])
            return NULL;

    /* instance name: name__tags */
    buf[0] = 0;
    snprintf(buf, sizeof buf, "%s", (char *)get_tok_str(t->name_tok, NULL));
    for (j = 0; j < t->nparams; j++) {
        int bt = found[j].t & VT_BTYPE;
        const char *s = "x";
        if (bt == VT_INT) s = (found[j].t & VT_UNSIGNED) ? "j" : "i";
        else if (bt == VT_LLONG) s = (found[j].t & VT_UNSIGNED) ? "y" : "x";
        else if (bt == VT_SHORT) s = (found[j].t & VT_UNSIGNED) ? "t" : "s";
        else if (bt == VT_BYTE) s = (found[j].t & VT_UNSIGNED) ? "c" : "b";
        else if (bt == VT_FLOAT) s = "f";
        else if (bt == VT_DOUBLE) s = "d";
        else if (bt == VT_BOOL) s = "o";
        else if (bt == VT_STRUCT) {
            Sym *cs = found[j].ref;
            snprintf(tag, sizeof tag, "%s",
                     (char *)get_tok_str(cs ? (cs->v & ~(SYM_FIELD | SYM_STRUCT)) : 0, NULL));
            s = tag;
        } else if (bt == VT_PTR) s = "P";
        strcat(buf, "__");
        strcat(buf, s);
        if ((found[j].t & VT_REFERENCE))
            strcat(buf, "R");
    }
    nv = tok_alloc(buf, strlen(buf))->tok;

    /* cache */
    for (i = 0; i < t->nb_inst; i++)
        if (t->inst_tok[i] == nv)
            return t->inst_sym[i];

    /* concrete FUNC type */
    tpp_subst_type2(&rt, &t->generic->ref->type, t->nparams,
                    t->param_marker, found);
    for (i = 0; i < nps; i++) {
        Sym *ns = sym_push2(pq, SYM_FIELD, 0, 0);
        tpp_subst_type2(&ns->type, &ps[i]->type, t->nparams,
                        t->param_marker, found);
        ns->v = ps[i]->v;
        pq = &ns->next;
    }
    fs = sym_push2(&plist, SYM_FIELD, 0, 0);
    fs->type = rt;
    fs->next = plist;
    ft.t = VT_FUNC;
    ft.ref = fs;

    fn = external_global_sym(nv, &ft, 0);
    ov = tpp_ovl_get(NULL, t->name_tok);
    tpp_ovl_add(ov, fn, &ft);
    if (t->nb_inst < 8) {
        t->inst_tok[t->nb_inst] = nv;
        t->inst_sym[t->nb_inst] = fn;
        t->nb_inst++;
    }

    /* queue the substituted header + body for compilation */
    {
        TokenString *q = tok_str_alloc();
        TokenString *body = tpp_toks_copy(t->body);
        TokenString *hdr = tpp_toks_copy(t->hdr);
        for (j = 0; j < t->nparams; j++) {
            TokenString *rep = tpp_type_tokens_of(&found[j]);
            TokenString *b2 = tpp_subst_tokens(body, t->param_tok[j], rep);
            TokenString *h2 = tpp_subst_tokens(hdr, t->param_tok[j], rep);
            body = b2;
            hdr = h2;
        }
        tpp_toks_append(q, hdr);
        /* re-name: header carries the template's own name; rewrite it */
        {
            /* find the name token in hdr (the one equal to t->name_tok) */
            TokenString *q2 = tok_str_alloc();
            int ii = 0, nn = hdr->len - 2;
            while (ii < nn) {
                int tk = hdr->str[ii], st = tpp_tok_stride(&hdr->str[ii], tk), k;
                if (tk == t->name_tok)
                    tok_str_add(q2, nv);
                else
                    for (k = 0; k < st; k++)
                        q2->str[q2->len + k] = hdr->str[ii + k];
                if (tk != t->name_tok)
                    q2->len += st;
                ii += st;
            }
            q = tok_str_alloc();
            tpp_toks_append(q, q2);
        }
        tpp_toks_append(q, body);
        tok_str_add(q, 0);
        tok_str_add(q, 0);
        tpp_tpl_queue(q);
    }
    return fn;
}

/* parse <...> type args after Name; leaves tok after the closing '>' */
static int tpp_parse_tpl_args(TokenString **pargs, int maxp)
{
    int n = 0;
    if (tok != TOK_LT)
        return 0;
    next();
    while (tok != TOK_GT && tok != TOK_SHR && tok != TOK_EOF && n < maxp) {
        TokenString *a = tok_str_alloc();
        int depth = 0, synth = 0;
        while (tok != TOK_EOF) {
            if (tok == ',') {
                if (depth <= 0)
                    break;
            } else if (tok == TOK_GT) {
                if (depth <= 0)
                    break;
                depth--;
            } else if (tok == TOK_SHR) {
                if (depth <= 0)
                    break;
                if (depth == 1) {
                    /* inner close + this close: synthesize one '>' */
                    synth = 1;
                    break;
                }
                depth -= 2;
            } else if (tok == TOK_LT)
                depth++;
            tok_str_add2(a, tok, &tokc);
            next();
        }
        if (synth)
            tok_str_add(a, TOK_GT);
        tok_str_add(a, 0);
        tok_str_add(a, 0);
        pargs[n++] = a;
        if (tok == ',') {
            next();
            continue;
        }
        break;
    }
    /* consume one '>' (split '>>' when needed) */
    if (tok == TOK_GT)
        next();
    else if (tok == TOK_SHR) {
        next();
        unget_tok(TOK_GT);
    }
    return n;
}

/* instantiate a class template at `Name<Args>`; tok after '>' on entry */
static void tpp_tpl_use_class(int name_tok, CType *type)
{
    TppTpl *t = tpp_tpl_find(1, name_tok);
    TokenString *args[TPP_TPL_MAXP];
    int nargs, i;
    char buf[128], tag[32];
    int nv;
    CType type1;

    if (!t)
        return;
    nargs = tpp_parse_tpl_args(args, TPP_TPL_MAXP);
    if (nargs != t->nparams)
        tcc_error("T++: wrong number of template arguments");
    snprintf(buf, sizeof buf, "%s",
             (char *)get_tok_str(name_tok, NULL));
    for (i = 0; i < nargs; i++) {
        strcat(buf, "__");
        /* tag from the arg tokens' first word */
        snprintf(tag, sizeof tag, "%s",
                 (char *)get_tok_str(args[i]->str[0], NULL));
        strcat(buf, tag);
    }
    nv = tok_alloc(buf, strlen(buf))->tok;
    {
        Sym *ex = struct_find(nv);
        if (ex) {
            type->t = (ex->type.t & ~VT_TYPEDEF);
            type->ref = ex;
            return;
        }
    }
    /* substituted body */
    {
        TokenString *body = tpp_toks_copy(t->body);
        for (i = 0; i < nargs; i++) {
            TokenString *b2 = tpp_subst_tokens(body, t->param_tok[i], args[i]);
            body = b2;
        }
        /* inject: kw <name> { body } then struct_decl parses it */
        {
            TokenString *inj = tok_str_alloc();
            tok_str_add(inj, t->kind_kw);
            tok_str_add(inj, nv);
            tok_str_add(inj, '{');
            tpp_toks_append(inj, body);
            /* body already includes the braces? no: body = full {..} capture */
            tok_str_add(inj, 0);
            tok_str_add(inj, 0);
            tpp_replay(inj, tok);
        }
    }
    struct_decl(&type1, VT_STRUCT);
    type->t = type1.t;
    type->ref = type1.ref;
}
""")
open('tccgen.c','w').write(src)
print("T2C part 1 (helpers) applied")
