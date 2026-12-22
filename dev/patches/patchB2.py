#!/usr/bin/env python3
# T++ PATCH B2+B3: member initializer lists + automatic destructor calls.
src = open('t++gen.c').read()

# ---- 1) support code: dtor registry, emitter, init lists ----
old = "/* Method call: stack holds [func-value][this-pointer-value], tok at '('."
assert src.count(old) == 1
src = src.replace(old, """/* ---- automatic destruction of locals with destructors ---- */
static Sym **tpp_dtor_objs;
static int nb_tpp_dtor_objs;
static int tpp_fn_dtor_mark;
static int tpp_loop_marks[64];
static int tpp_cont_marks[64];
static int tpp_loop_depth;

static void tpp_dtor_add(Sym *o)
{
    tpp_dtor_objs = tpp_realloc(tpp_dtor_objs,
                                (nb_tpp_dtor_objs + 1) * sizeof(Sym *));
    tpp_dtor_objs[nb_tpp_dtor_objs++] = o;
}

static void tpp_dtor_emit_from(int mark)
{
    int i;
    for (i = nb_tpp_dtor_objs - 1; i >= mark; i--) {
        Sym *o = tpp_dtor_objs[i];
        TppClass *rr;
        Sym *dt;
        if ((o->type.t & VT_BTYPE) != VT_STRUCT || !o->type.ref)
            continue;
        rr = tpp_class_find(o->type.ref);
        dt = rr ? rr->dtor : NULL;
        if (!dt)
            continue;
        /* dtor(o) */
        vset(&o->type, o->r, o->sc.c);
        vtop->sym = o;
        if (o->r & VT_SYM)
            vtop->c.i = 0;
        gaddrof();
        vset(&dt->type, dt->r, dt->sc.c);
        vtop->sym = dt;
        if (dt->r & VT_SYM)
            vtop->c.i = 0;
        vswap();
        gfunc_call(1);
        vpop();
    }
    nb_tpp_dtor_objs = mark;
}

/* ---- member initializer lists ---- */
typedef struct TppInitItem {
    int name;
    TokenString *e;
    struct TppInitItem *next;
} TppInitItem;
static TppInitItem *tpp_cur_inits;

static void tpp_emit_init_list(void)
{
    TppInitItem *it = tpp_cur_inits;
    TppClass *reg = cur_class_sym ? tpp_class_find(cur_class_sym) : NULL;
    tpp_cur_inits = NULL;
    for (; it; it = it->next) {
        Sym *ts = sym_find(tpp_get_this_tok());
        Sym *owner, *f;
        int tailv;
        if (!ts)
            tpp_error("T++ v1: initializer list outside a constructor");
        if (reg && reg->base &&
            it->name == ((reg->base->v & ~(SYM_FIELD|SYM_STRUCT)))) {
            /* base-class constructor: Base(args...) */
            TppClass *br = tpp_class_find(reg->base);
            Sym *bctor = br ? br->ctor : NULL;
            Sym *sa;
            int nb = 1;
            if (!bctor)
                continue;
            vset(&ts->type, ts->r, ts->sc.c);
            vtop->sym = ts;
            if (ts->r & VT_SYM)
                vtop->c.i = 0;
            vset(&bctor->type, bctor->r, bctor->sc.c);
            vtop->sym = bctor;
            if (bctor->r & VT_SYM)
                vtop->c.i = 0;
            vswap();
            vtop->type = char_pointer_type;
            sa = bctor->type.ref->next->next;
            tailv = tok;
            tpp_replay(it->e, tailv);
            if (tok != tailv) {
                for (;;) {
                    expr_eq();
                    gfunc_param_typed(bctor->type.ref, sa);
                    nb++;
                    if (sa)
                        sa = sa->next;
                    if (tok == ',') {
                        next();
                        continue;
                    }
                    break;
                }
            }
            gfunc_call(nb);
            vpop();
            continue;
        }
        /* field: this->name = expr */
        f = tpp_find_field2(cur_class_sym, it->name, &owner);
        if (!f)
            tpp_error("T++ v1: unknown member '%s' in initializer list",
                      get_tok_str(it->name, NULL));
        vset(&ts->type, ts->r, ts->sc.c);
        vtop->sym = ts;
        if (ts->r & VT_SYM)
            vtop->c.i = 0;
        indir();
        gaddrof();
        vtop->type = char_pointer_type;
        vpushi(f->sc.c);
        gen_op('+');
        vtop->type = f->type;
        vtop->r |= lvalue_type(vtop->type.t);
        tailv = tok;
        tpp_replay(it->e, tailv);
        expr_eq();
        gen_assign_cast(&f->type);
        vstore();
        vpop();
    }
}

/* Method call: stack holds [func-value][this-pointer-value], tok at '('.""")

# ---- 2) tpp_compile_method: parse init list before gen_function ----
old = """    cur_text_section = text_section;
    gen_function(fn);
    cur_class_sym = save_cls;"""
assert src.count(old) == 1
src = src.replace(old, """    cur_text_section = text_section;
    /* T++: member initializer list */
    tpp_cur_inits = NULL;
    if (is_ctor && tok == ':') {
        TppInitItem **ptail = &tpp_cur_inits;
        next();
        for (;;) {
            TppInitItem *it;
            if (tok < TOK_IDENT)
                expect("member or base name in initializer list");
            it = (TppInitItem*)tpp_mallocz(sizeof(TppInitItem));
            it->name = tok;
            next();
            if (tok != '(')
                expect("(");
            next();
            it->e = tpp_capture(')', 0);
            /* tok == ')' now */
            next();
            *ptail = it;
            ptail = &it->next;
            if (tok == ',') {
                next();
                continue;
            }
            break;
        }
    }
    gen_function(fn);
    tpp_cur_inits = NULL;
    cur_class_sym = save_cls;""")

# ---- 3) gen_function: fn dtor mark + emit init list after prolog ----
old = """    gfunc_prolog(&sym->type);"""
assert src.count(old) == 1
src = src.replace(old, """    gfunc_prolog(&sym->type);
    tpp_fn_dtor_mark = nb_tpp_dtor_objs;
    tpp_emit_init_list();""")

# ---- 4) block() '{' scope: dtor mark + emit at scope exit ----
old = """        s = local_stack;
        llabel = local_label_stack;
        ++local_scope;"""
assert src.count(old) == 1
src = src.replace(old, """        s = local_stack;
        llabel = local_label_stack;
        ++local_scope;
        {
        int tpp_scope_mark = nb_tpp_dtor_objs;""")

old = """\t/* In the is_expr case (a statement expression is finished here),
	   vtop might refer to symbols on the local_stack.  Either via the
	   type or via vtop->sym.  We can't pop those nor any that in turn
	   might be referred to.  To make it easier we don't roll back
	   any symbols in that case; some upper level call to block() will
	   do that.  We do have to remove such symbols from the lookup
	   tables, though.  sym_pop will do that.  */
	sym_pop(&local_stack, s, is_expr);"""
assert src.count(old) == 1
src = src.replace(old, """\t/* In the is_expr case (a statement expression is finished here),
	   vtop might refer to symbols on the local_stack.  Either via the
	   type or via vtop->sym.  We can't pop those nor any that in turn
	   might be referred to.  To make it easier we don't roll back
	   any symbols in that case; some upper level call to block() will
	   do that.  We do have to remove such symbols from the lookup
	   tables, though.  sym_pop will do that.  */
        if (!is_expr)
            tpp_dtor_emit_from(tpp_scope_mark);
        }
	sym_pop(&local_stack, s, is_expr);""")

# ---- 5) return: run destructors ----
old = """    } else if (tok == TOK_RETURN) {
        next();
        if (tok != ';') {
            gexpr();
            if (func_vt.t & VT_REFERENCE) {
                gaddrof();
                vtop->type.t &= ~VT_REFERENCE;
            }
            gen_assign_cast(&func_vt);
            if ((func_vt.t & VT_BTYPE) == VT_VOID)
                vtop--;
            else
                gfunc_return(&func_vt);
        }
        skip(';');"""
assert src.count(old) == 1
src = src.replace(old, """    } else if (tok == TOK_RETURN) {
        next();
        if (tok != ';') {
            gexpr();
            if (func_vt.t & VT_REFERENCE) {
                gaddrof();
                vtop->type.t &= ~VT_REFERENCE;
            }
            gen_assign_cast(&func_vt);
            tpp_dtor_emit_from(tpp_fn_dtor_mark);
            if ((func_vt.t & VT_BTYPE) == VT_VOID)
                vtop--;
            else
                gfunc_return(&func_vt);
        } else {
            tpp_dtor_emit_from(tpp_fn_dtor_mark);
        }
        skip(';');""")

# ---- 6) break/continue: run destructors of exited scopes ----
old = """    } else if (tok == TOK_BREAK) {
        /* compute jump */
        if (!bsym)
            tpp_error("cannot break");
        *bsym = gjmp(*bsym);"""
assert src.count(old) == 1
src = src.replace(old, """    } else if (tok == TOK_BREAK) {
        /* compute jump */
        if (!bsym)
            tpp_error("cannot break");
        if (tpp_loop_depth > 0)
            tpp_dtor_emit_from(tpp_loop_marks[tpp_loop_depth - 1]);
        *bsym = gjmp(*bsym);""")

old = """    } else if (tok == TOK_CONTINUE) {
        /* compute jump */
        if (!csym)
            tpp_error("cannot continue");
        *csym = gjmp(*csym);"""
assert src.count(old) == 1
src = src.replace(old, """    } else if (tok == TOK_CONTINUE) {
        /* compute jump */
        if (!csym)
            tpp_error("cannot continue");
        if (tpp_loop_depth > 0)
            tpp_dtor_emit_from(tpp_cont_marks[tpp_loop_depth - 1]);
        *csym = gjmp(*csym);""")

# ---- 7) loops: push/pop dtor marks ----
old = """        a = gvtst(1, 0);
        b = 0;
        ++local_scope;
	saved_nocode_wanted = nocode_wanted;
        block(&a, &b, 0);
	nocode_wanted = saved_nocode_wanted;
        --local_scope;"""
assert src.count(old) == 1
src = src.replace(old, """        a = gvtst(1, 0);
        b = 0;
        ++local_scope;
	saved_nocode_wanted = nocode_wanted;
        tpp_loop_marks[tpp_loop_depth] = nb_tpp_dtor_objs;
        tpp_cont_marks[tpp_loop_depth] = nb_tpp_dtor_objs;
        tpp_loop_depth++;
        block(&a, &b, 0);
        tpp_loop_depth--;
	nocode_wanted = saved_nocode_wanted;
        --local_scope;""")

old = """    if (tok == TOK_DO) {
	int saved_nocode_wanted;
	nocode_wanted &= ~0x20000000;
        next();
        a = 0;
        b = 0;
        d = ind;
	saved_nocode_wanted = nocode_wanted;
        block(&a, &b, 0);"""
assert src.count(old) == 1
src = src.replace(old, """    if (tok == TOK_DO) {
	int saved_nocode_wanted;
	nocode_wanted &= ~0x20000000;
        next();
        a = 0;
        b = 0;
        d = ind;
	saved_nocode_wanted = nocode_wanted;
        tpp_loop_marks[tpp_loop_depth++] = nb_tpp_dtor_objs;
        block(&a, &b, 0);
        tpp_loop_depth--;""")

open('t++gen.c','w').write(src)
print("B2+B3 core in (for-loop + goto + alloc hook next)")
