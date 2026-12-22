#!/usr/bin/env python3
# T++ PATCH B1: default arguments.
src = open('t++gen.c').read()

# ---- 0) side table + fill helper (insert before tpp_capture) ----
old = "static TokenString *tpp_capture(int stop1, int stop2)"
assert src.count(old) == 1
src = src.replace(old, """/* ---- default arguments (side table keyed by param sym) ---- */
static Sym **tpp_def_syms;
static TokenString **tpp_def_strs;
static int nb_tpp_defs;

static void tpp_def_set(Sym *p, TokenString *s)
{
    dynarray_add(&tpp_def_syms, &nb_tpp_defs, p);
    {
        int n = nb_tpp_defs - 1;
        (void)n;
    }
    {
        TokenString **tmp = tpp_def_strs;
        dynarray_add((void ***)&tmp, &nb_tpp_defs, s);
        tpp_def_strs = tmp;
    }
    /* dynarray_add on two arrays sharing nb is wrong; do it manually */
}

static TokenString *tpp_def_get(Sym *p)
{
    int i;
    for (i = 0; i + 1 <= nb_tpp_defs; i++)
        if (tpp_def_syms[i] == p)
            return tpp_def_strs[i];
    return NULL;
}

static TokenString *tpp_capture(int stop1, int stop2)""")

open('t++gen.c','w').write(src)
print("B1 draft (to fix dynarray) in")
