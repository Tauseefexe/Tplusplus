#!/usr/bin/env python3
# T++ Tier 2 Phase C part 2: fixes + hooks.
src = open('t++gen.c').read()

# ---- fix (d): struct_decl forward decl for the template helpers ----
old = "/* ---------------- templates (T++ Tier 2) ---------------- */"
assert src.count(old) == 1
src = src.replace(old, "static void struct_decl(CType *type, int u);\n\n/* ---------------- templates (T++ Tier 2) ---------------- */")

# ---- fix (a): injection must not add extra braces (body includes them) ----
old = """            tok_str_add(inj, t->kind_kw);
            tok_str_add(inj, nv);
            tok_str_add(inj, '{');
            tpp_toks_append(inj, body);
            /* body already includes the braces? no: body = full {..} capture */"""
assert src.count(old) == 1
src = src.replace(old, """            tok_str_add(inj, t->kind_kw);
            tok_str_add(inj, nv);
            tpp_toks_append(inj, body);""")

# ---- fix (b): fs self-loop ----
old = """    fs = sym_push2(&plist, SYM_FIELD, 0, 0);
    fs->type = rt;
    fs->next = plist;
    ft.t = VT_FUNC;
    ft.ref = fs;"""
assert src.count(old) == 1
src = src.replace(old, """    {
        Sym *params = plist;
        plist = NULL;
        fs = sym_push2(&plist, SYM_FIELD, 0, 0);
        fs->type = rt;
        fs->next = params;
    }
    ft.t = VT_FUNC;
    ft.ref = fs;""")

# ---- fix (c): class kw visibility for injected class templates ----
old = """        tpp_replay(inj, tok);
        }
    }
    struct_decl(&type1, VT_STRUCT);"""
assert src.count(old) == 1
src = src.replace(old, """        tpp_replay(inj, tok);
        }
    }
    tpp_class_kw = (t->kind_kw == TOK_CLASS);
    struct_decl(&type1, VT_STRUCT);
    tpp_class_kw = 0;""")

# ---- TppOvl gains a template back-pointer ----
old = """typedef struct TppOvl {
    Sym *cls;      /* NULL = free functions */
    int name_tok;  /* 0 = constructor, -1 = destructor */
    Sym *fns[TPP_OVL_MAX];
    int nb;
} TppOvl;"""
assert src.count(old) == 1
src = src.replace(old, """typedef struct TppOvl {
    Sym *cls;
    int name_tok;
    Sym *fns[TPP_OVL_MAX];
    int nb;
    struct TppTpl *tpl;
} TppOvl;""")

# ---- decl0: template header + job queue drain ----
old = """    while (1) {
        parse_flags = 0;"""
assert src.count(old) == 1
src = src.replace(old, """    while (1) {
        /* T++: compile queued function-template instantiations */
        if (CXX && tpp_tpl_jobs) {
            TppTplJob *j = tpp_tpl_jobs;
            tpp_tpl_jobs = j->next;
            tpp_replay(j->text, tok);
        }
        /* T++: template<class T> ... */
        if (CXX && tok == TOK_TEMPLATE) {
            int ntp = 0;
            next();
            if (tok != TOK_LT)
                tpp_error("T++: expected '<' after template");
            next();
            while (tok != TOK_GT && tok != TOK_EOF) {
                if (tok == TOK_CLASS || tok == TOK_TYPENAME) {
                    next();
                    if (tok == ',' || tok == TOK_GT)
                        continue;
                    if (tok < TOK_IDENT)
                        tpp_error("T++: template type parameter expected");
                    if (ntp >= TPP_TPL_MAXP)
                        tpp_error("T++: too many template parameters");
                    {
                        CType mt;
                        Sym *m;
                        memset(&mt, 0, sizeof mt);
                        mt.t = VT_STRUCT;
                        m = sym_push(tok, &mt, VT_CONST | VT_SYM, 0);
                        m->type.t = VT_STRUCT;
                        m->type.ref = m;
                        tpp_tpl_hdr_tok[ntp] = tok;
                        tpp_tpl_hdr_marker[ntp] = m;
                        ntp++;
                    }
                    next();
                    if (tok == '=')
                        tpp_error("T++: default template arguments not supported");
                } else if (tok == ',') {
                    next();
                } else {
                    tpp_error("T++: only type template parameters are supported");
                }
            }
            if (tok != TOK_GT)
                expect("'>'");
            next();
            tpp_tpl_hdr_n = ntp;
            tpp_tpl_pending = 1;
            if (tok == TOK_STRUCT || tok == TOK_CLASS || tok == TOK_UNION) {
                int kw = tok, name_tok = 0;
                TokenString *body;
                TppTpl *tpl;
                next();
                if (tok < TOK_IDENT)
                    tpp_error("T++: template class needs a name");
                name_tok = tok;
                next();
                if (tok != '{')
                    tpp_error("T++: template class needs a body");
                body = tpp_capture_thru('}');
                if (tok == ';')
                    next();
                tpl = tpp_mallocz(sizeof(TppTpl));
                tpl->is_class = 1;
                tpl->kind_kw = kw;
                tpl->name_tok = name_tok;
                tpl->body = body;
                tpl->nparams = ntp;
                memcpy(tpl->param_tok, tpp_tpl_hdr_tok, sizeof(tpp_tpl_hdr_tok));
                memcpy(tpl->param_marker, tpp_tpl_hdr_marker, sizeof(tpp_tpl_hdr_marker));
                tpl->next = tpp_tpls;
                tpp_tpls = tpl;
                tpp_tpl_pending = 0;
                goto the_end;
            }
            {
                TokenString *hdr = tpp_capture_thru(')');
                CType ftype;
                AttributeDef ad;
                int v = 0;
                TokenString *body;
                TppTpl *tpl;
                memset(&ad, 0, sizeof ad);
                tpp_replay(hdr, tok);
                if (!parse_btype(&ftype, &ad))
                    tpp_error("T++: template function needs a return type");
                type_decl(&ftype, &ad, &v, TYPE_DIRECT);
                if (!v)
                    tpp_error("T++: template function needs a name");
                if (tok == '{')
                    body = tpp_capture_thru('}');
                else {
                    body = tok_str_alloc();
                    tok_str_add(body, '{');
                    tok_str_add(body, '}');
                    tok_str_add(body, 0);
                    tok_str_add(body, 0);
                    if (tok == ';')
                        next();
                }
                tpl = tpp_mallocz(sizeof(TppTpl));
                tpl->is_class = 0;
                tpl->name_tok = v;
                tpl->generic = tpp_mallocz(sizeof(CType));
                *tpl->generic = ftype;
                tpl->hdr = hdr;
                tpl->body = body;
                tpl->nparams = ntp;
                memcpy(tpl->param_tok, tpp_tpl_hdr_tok, sizeof(tpp_tpl_hdr_tok));
                memcpy(tpl->param_marker, tpp_tpl_hdr_marker, sizeof(tpp_tpl_hdr_marker));
                tpl->next = tpp_tpls;
                tpp_tpls = tpl;
                (void)external_global_sym(v, &ftype, 0);
                tpp_ovl_get(NULL, v)->tpl = tpl;
                tpp_tpl_pending = 0;
                goto the_end;
            }
        }
        parse_flags = 0;""")

# ---- parse_btype: plain Name<Args> hook ----
old = """                if (ts && ((ts->type.t & VT_BTYPE) == VT_STRUCT ||
                           (ts->type.t & VT_BTYPE) == VT_UNION ||
                           IS_ENUM(ts->type.t))) {
                    t &= ~(VT_BTYPE|VT_LONG);
                    u = t & ~(VT_CONSTANT | VT_VOLATILE), t ^= u;
                    type->t = (ts->type.t & ~VT_TYPEDEF) | u;
                    type->ref = ts;
                    if (t)
                        parse_btype_qualify(type, t);
                    t = type->t;
                    next();
                    typespec_found = 1;
                    st = bt = -2;
                    break;
                }
                goto the_end;"""
assert src.count(old) == 1
src = src.replace(old, """                if (ts && ((ts->type.t & VT_BTYPE) == VT_STRUCT ||
                           (ts->type.t & VT_BTYPE) == VT_UNION ||
                           IS_ENUM(ts->type.t))) {
                    int nmtk = tok;
                    t &= ~(VT_BTYPE|VT_LONG);
                    u = t & ~(VT_CONSTANT | VT_VOLATILE), t ^= u;
                    type->t = (ts->type.t & ~VT_TYPEDEF) | u;
                    type->ref = ts;
                    if (t)
                        parse_btype_qualify(type, t);
                    t = type->t;
                    next();
                    /* T++: class template use `Name<Args>` */
                    if (CXX && tok == TOK_LT && tpp_tpl_find(1, nmtk)) {
                        CType t1;
                        tpp_tpl_use_class(nmtk, &t1);
                        type->t = (t1.t & ~VT_TYPEDEF) | u;
                        type->ref = t1.ref;
                        if (t)
                            parse_btype_qualify(type, t);
                        t = type->t;
                    }
                    typespec_found = 1;
                    st = bt = -2;
                    break;
                }
                goto the_end;""")

# ---- parse_btype: qualified Name<Args> hook ----
old = """                    if (ts2 && (((ts2->type.t & VT_BTYPE) == VT_STRUCT ||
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
                        break;
                    }"""
assert src.count(old) == 1
src = src.replace(old, """                    if (ts2 && (((ts2->type.t & VT_BTYPE) == VT_STRUCT ||
                                (ts2->type.t & VT_BTYPE) == VT_UNION ||
                                IS_ENUM(ts2->type.t)))) {
                        t &= ~(VT_BTYPE|VT_LONG);
                        u = t & ~(VT_CONSTANT | VT_VOLATILE), t ^= u;
                        type->t = (ts2->type.t & ~VT_TYPEDEF) | u;
                        type->ref = ts2;
                        if (t)
                            parse_btype_qualify(type, t);
                        t = type->t;
                        /* T++: `N::Name<Args>` */
                        if (CXX && tok == TOK_LT && tpp_tpl_find(1, tk2)) {
                            CType t1;
                            tpp_tpl_use_class(tk2, &t1);
                            type->t = (t1.t & ~VT_TYPEDEF) | u;
                            type->ref = t1.ref;
                            if (t)
                                parse_btype_qualify(type, t);
                            t = type->t;
                        }
                        typespec_found = 1;
                        st = bt = -2;
                        break;
                    }""")

# ---- tpp_ovl_resolve: template instantiation hook ----
old = """static Sym *tpp_ovl_resolve(TppOvl *ov, SValue *args, int nreal, const char *ctx)
{
    int i, j, best_score = 1 << 30, best_total = 1 << 30;
    int best_i = -1, nbest = 0;
    for (i = 0; i < ov->nb; i++) {"""
assert src.count(old) == 1
src = src.replace(old, """static Sym *tpp_ovl_resolve(TppOvl *ov, SValue *args, int nreal, const char *ctx)
{
    int i, j, best_score = 1 << 30, best_total = 1 << 30;
    int best_i = -1, nbest = 0;
    if (ov->tpl) {
        tpp_tpl_instantiate_fn(ov->tpl, args, nreal);
    }
    for (i = 0; i < ov->nb; i++) {""")

# ---- free call site: template-aware defer ----
old = """            TppOvl *ov = tpp_ovl_by_member(vtop->sym);
            int defer = (ov && ov->nb >= 2);"""
assert src.count(old) == 1
src = src.replace(old, """            TppOvl *ov = tpp_ovl_by_member(vtop->sym);
            if (!ov && vtop->sym)
                ov = tpp_ovl_find(NULL, vtop->sym->v & ~(SYM_FIELD | SYM_STRUCT));
            int defer = (ov && (ov->nb >= 2 || ov->tpl));""")

open('t++gen.c','w').write(src)
print("T2C part 2 (hooks) applied")
