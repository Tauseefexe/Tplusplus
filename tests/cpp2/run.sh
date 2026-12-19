#!/bin/sh
# T++ C++ feature battery (Tier-2): namespaces, templates, operator
# overloading, exceptions, RTTI, mini-STL, plus regression tests.
# Each test must compile, run, and match its expected output exactly.
#
# Usage:  cd tests/cpp2 && sh run.sh          (after building ../../tcc)
# Env:    TCC=/path/to/tcc   (default: ../../tcc)

TCC="${TCC:-../../tcc}"
OUT="${TMPDIR:-/tmp}/tpp-cpp2-$$"
mkdir -p "$OUT"
fail=0
total=0

for src in tpl1 tpc1 ov1 ov5 poly eh0 eh1 eh2 rt1 stl1 nscall; do
    total=$((total + 1))
    if ! "$TCC" "$src.cpp" -o "$OUT/$src.bin" > "$OUT/$src.err" 2>&1; then
        echo "FAIL(compiled) $src:"
        sed 's/^/    /' "$OUT/$src.err"
        fail=$((fail + 1))
        continue
    fi
    if ! "$OUT/$src.bin" > "$OUT/$src.out" 2>&1; then
        echo "FAIL(exit) $src:"
        sed 's/^/    /' "$OUT/$src.out"
        fail=$((fail + 1))
        continue
    fi
    if diff -u "expected/$src.out" "$OUT/$src.out" > "$OUT/$src.diff" 2>&1; then
        echo "PASS $src"
    else
        echo "FAIL(output) $src:"
        sed 's/^/    /' "$OUT/$src.diff"
        fail=$((fail + 1))
    fi
done

# big.cpp: stress test (classes, templates, namespaces, exceptions) --
# must compile, link and run to its known checksum.
total=$((total + 1))
if "$TCC" big.cpp -o "$OUT/big.bin" > "$OUT/big.err" 2>&1 \
   && [ "$("$OUT/big.bin" 2>/dev/null)" = "sum=36019" ]; then
    echo "PASS big (stress)"
else
    echo "FAIL big (stress)"
    fail=$((fail + 1))
fi

rm -rf "$OUT"
echo "== $((total - fail)) passed, $fail failed =="
[ "$fail" = 0 ]
