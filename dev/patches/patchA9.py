#!/usr/bin/env python3
# T++ PATCH A9: revert '::' lexing (breaks G++ asm ':::'); detect '::' at
# parse level with unget_tok pushback.
p = open('t++pp.c').read()
new = """    case ':':
        PEEKC(c, p);
        if (c == ':') {
            p++;
            tok = TOK_DCOLON;
            break;
        }
        tok = ':';
        break;"""
old = """    case ':':
        PEEKC(c, p);
        if (c == ':') {
            p++;
            tok = TOK_DCOLON;
            break;
        }
        tok = ':';
        break;"""
assert p.count(new) == 1
# rebuild the simple-token group including ':'
start = p.find("    case ':':\n        PEEKC(c, p);")
assert start > 0
end = p.find("    parse_simple:\n        tok = c;\n        p++;", start)
assert end > start
region = p[start:end]
p = p[:start] + """    case ':':
    case '?':
    case '~':
    case '@': /* only used in assembler */
""" + p[end:]
open('t++pp.c','w').write(p)
print("lexer reverted")

src = open('t++gen.c').read()

# unary S:: handler: colon dance
old = """        s = sym_find(t);
        if (tok == TOK_DCOLON) {
            /* T++: `S::n`, `S::f(...)`, `E::x` */
            int q = t;
            Sym *qcls;
            TppStatic *st;
            next(); /* consume the second ':' */
            next();"""
assert src.count(old) == 1
src = src.replace(old, """        s = sym_find(t);
        if (tok == ':') {
            next();
            if (tok != ':') {
                /* plain ':' (e.g. the ternary operator): push back */
                unget_tok(tok);
                tok = ':';
                goto tpp_no_ql;
            }
            /* T++: `S::n`, `S::f(...)`, `E::x` */
            int q = t;
            Sym *qcls;
            TppStatic *st;""")

# close the dance: the block previously ended before `if (!s && in_method...`
old = """            tpp_global_only = 0;
        }
        if (!s && in_method && !tpp_global_only) {"""
assert src.count(old) == 1
src = src.replace(old, """            tpp_global_only = 0;
        }
    tpp_no_ql: ;
        if (!s && in_method && !tpp_global_only) {""")

# type_decl qualified name: colon dance
old = """        if (tok == TOK_DCOLON) {
            /* T++: qualified declarator name, e.g. `int S::n = 5;` */
            tpp_decl_qual_tok = *v;
            next();
            if (tok < TOK_UIDENT)
                expect("identifier after '::'");
            *v = tok;
            next();
        }"""
assert src.count(old) == 1
src = src.replace(old, """        if (tok == ':') {
            next();
            if (tok == ':') {
                /* T++: qualified declarator name, e.g. `int S::n = 5;` */
                tpp_decl_qual_tok = *v;
                next();
                if (tok < TOK_UIDENT)
                    expect("identifier after '::'");
                *v = tok;
                next();
            } else {
                unget_tok(tok);
                tok = ':';
            }
        }""")

open('t++gen.c','w').write(src)
print("A9 in")
