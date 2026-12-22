#!/usr/bin/env python3
# T++ PATCH B3 tail: forward decls, DO marks, FOR marks, goto guard, alloc hook.
src = open('t++gen.c').read()

# ---- forward decls for capture/replay (used by init lists earlier) ----
old = "static void tpp_dtor_add(Sym *o)"
assert src.count(old) == 1
src = src.replace(old, """static TokenString *tpp_capture(int stop1, int stop2);
static void tpp_replay(TokenString *s, int tail);
static void tpp_dtor_add(Sym *o)""")

# ---- DO handler: two-stack marks ----
old = """	saved_nocode_wanted = nocode_wanted;
        tpp_loop_marks[tpp_loop_depth++] = nb_tpp_dtor_objs;
        block(&a, &b, 0);
        tpp_loop_depth--;
        skip(TOK_WHILE);"""
assert src.count(old) == 1
src = src.replace(old, """	saved_nocode_wanted = nocode_wanted;
        tpp_loop_marks[tpp_loop_depth] = nb_tpp_dtor_objs;
        tpp_cont_marks[tpp_loop_depth] = nb_tpp_dtor_objs;
        tpp_loop_depth++;
        block(&a, &b, 0);
        tpp_loop_depth--;
        skip(TOK_WHILE);""")

# ---- FOR handler: marks + end-of-loop destruction of for-init objects ----
old = """    } else if (tok == TOK_FOR) {
        int e;
	int saved_nocode_wanted;
	nocode_wanted &= ~0x20000000;
        next();
        skip('(');
        s = local_stack;
        ++local_scope;"""
assert src.count(old) == 1
src = src.replace(old, """    } else if (tok == TOK_FOR) {
        int e;
        int tpp_for_dtor_mark;
	int saved_nocode_wanted;
	nocode_wanted &= ~0x20000000;
        next();
        skip('(');
        s = local_stack;
        ++local_scope;
        tpp_for_dtor_mark = nb_tpp_dtor_objs;""")

old = """        skip(')');
	saved_nocode_wanted = nocode_wanted;
        block(&a, &b, 0);
	nocode_wanted = saved_nocode_wanted;
        gjmp_addr(c);
        gsym(a);
        gsym_addr(b, c);
        --local_scope;
        sym_pop(&local_stack, s, 0);"""
assert src.count(old) == 1
src = src.replace(old, """        skip(')');
	saved_nocode_wanted = nocode_wanted;
        tpp_cont_marks[tpp_loop_depth] = nb_tpp_dtor_objs;
        tpp_loop_marks[tpp_loop_depth] = tpp_for_dtor_mark;
        tpp_loop_depth++;
        block(&a, &b, 0);
        tpp_loop_depth--;
	nocode_wanted = saved_nocode_wanted;
        gjmp_addr(c);
        gsym(a);
        gsym_addr(b, c);
        --local_scope;
        tpp_dtor_emit_from(tpp_for_dtor_mark);
        sym_pop(&local_stack, s, 0);""")

# ---- goto: refuse when destructors would be skipped ----
old = """    if (tok == TOK_GOTO) {
        next();
        if (tok == '*' && gnu_ext) {"""
assert src.count(old) == 1
src = src.replace(old, """    if (tok == TOK_GOTO) {
        if (nb_tpp_dtor_objs > tpp_fn_dtor_mark)
            tpp_error("T++ v1: 'goto' across an object with a destructor is not supported");
        next();
        if (tok == '*' && gnu_ext) {""")

# ---- decl_initializer_alloc: register locals with destructors ----
old = """            sym = sym_push(v, type, r, addr);
            sym->a = ad->a;"""
assert src.count(old) == 1
src = src.replace(old, """            sym = sym_push(v, type, r, addr);
            sym->a = ad->a;
            /* T++: register for automatic destruction */
            if ((type->t & VT_BTYPE) == VT_STRUCT && type->ref) {
                TppClass *rr = tpp_class_find(type->ref);
                if (rr && rr->dtor)
                    tpp_dtor_add(sym);
            }""")

open('t++gen.c','w').write(src)
print("B3 tail in")
