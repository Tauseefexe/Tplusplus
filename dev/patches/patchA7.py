#!/usr/bin/env python3
# T++ PATCH A7 (v2): bug fixes (lexer ::, dtor name, class lookup fallback,
# scalar new with initializer). Steps idempotent.
import re

# ---- 1) lexer: correct '::' detection (PEEKC advances first) ----
p = open('tccpp.c').read()
old = """    case ':':
        if (*p == ':') {
            p++;
            tok = TOK_DCOLON;
            break;
        }
        goto parse_simple;"""
new = """    case ':':
        PEEKC(c, p);
        if (c == ':') {
            p++;
            tok = TOK_DCOLON;
        } else {
            tok = ':';
        }
        break;"""
if p.count(old) == 1:
    p = p.replace(old, new)
    open('tccpp.c','w').write(p)
else:
    assert new in p, "lexer state unknown"
print("lexer ok")

src = open('tccgen.c').read()

# ---- 2) dtor name check ----
old = """            int tpp_cur_vis = tpp_class_kw ? TPP_VIS_PRIVATE : TPP_VIS_PUBLIC;
            int tpp_m_virt = 0;
            tpp_class_kw = 0;"""
if src.count(old) == 1:
    src = src.replace(old, """            int tpp_cur_vis = tpp_class_kw ? TPP_VIS_PRIVATE : TPP_VIS_PUBLIC;
            int tpp_m_virt = 0;
            int tpp_cls_name_tok = v;
            tpp_class_kw = 0;""")
else:
    assert "tpp_cls_name_tok = v" in src

old = """                    dv = tok;
                    if (dv != v)
                        tcc_error("T++ v1: destructor name must match the class name");"""
if src.count(old) == 1:
    src = src.replace(old, """                    dv = tok;
                    if (dv != tpp_cls_name_tok)
                        tcc_error("T++ v1: destructor name must match the class name");""")
else:
    assert "dv != tpp_cls_name_tok" in src
print("dtor ok")

# ---- 3) class lookup fallback to struct_find ----
old = """            qcls = tpp_class_by_name_tok(q);
            if (qcls) {
                st = tpp_static_find(qcls, t);"""
if src.count(old) == 1:
    src = src.replace(old, """            qcls = tpp_class_by_name_tok(q);
            if (!qcls)
                qcls = struct_find(q);
            if (qcls) {
                st = tpp_static_find(qcls, t);""")
else:
    assert "qcls = struct_find(q);" in src

old = """                qcls = tpp_class_by_name_tok(q);
                if (!qcls)
                    tcc_error("T++ v1: '%s' is not a class/struct", get_tok_str(q, NULL));"""
if src.count(old) == 1:
    src = src.replace(old, """                qcls = tpp_class_by_name_tok(q);
                if (!qcls)
                    qcls = struct_find(q);
                if (!qcls)
                    tcc_error("T++ v1: '%s' is not a class/struct", get_tok_str(q, NULL));""")
else:
    assert "qcls = struct_find(q);" in src
print("lookup ok")

# ---- 4) scalar `new T(expr)` initializer ----
old = """        /* result: char* pointer on top; convert to T* */
        ptt = type;
        mk_pointer(&ptt);
        vtop->type = ptt;
        vtop->type.t &= ~VT_REFERENCE;"""
new4 = old + """
        /* scalar initializer: new T(expr) */
        if (!is_arr && (type.t & VT_BTYPE) != VT_STRUCT && tok == '(') {
            CType vt = type;
            SValue saved = *vtop;
            next();
            indir();
            if (tok != ')') {
                gexpr();
                gen_assign_cast(&vt);
            } else {
                vpushi(0);
                gen_assign_cast(&vt);
            }
            skip(')');
            vstore();
            vpop();
            vpush(&saved);
        }"""
if src.count(old) == 1:
    src = src.replace(old, new4)
else:
    assert "scalar initializer: new T(expr)" in src
print("scalar-new ok")

open('tccgen.c','w').write(src)
print("A7 in")
