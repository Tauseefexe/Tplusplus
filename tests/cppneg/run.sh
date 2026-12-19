#!/bin/bash
# each case: name | source | expected error fragment
TCC="/home/user/tinycc/tcc"
pass=0; fail=0
neg() {
  printf '%s' "$2" > /tmp/neg_$1.cpp
  out=$($TCC -c /tmp/neg_$1.cpp -o /tmp/neg_$1.o 2>&1)
  if [ $? -ne 0 ] && echo "$out" | grep -qiE "$3"; then
    echo "PASS(neg) $1"; pass=$((pass+1))
  else
    echo "FAIL(neg) $1 -- wanted error matching [$3]"; echo "$out" | head -2; fail=$((fail+1))
  fi
}
pos() {
  printf '%s' "$2" > /tmp/pos_$1.cpp
  out=$($TCC -c /tmp/pos_$1.cpp -o /tmp/pos_$1.o 2>&1)
  if [ $? -eq 0 ]; then
    echo "PASS(pos) $1"; pass=$((pass+1))
  else
    echo "FAIL(pos) $1"; echo "$out" | head -2; fail=$((fail+1))
  fi
}

neg knr      'int f(a,b) int a; int b; { return a+b; }
int main(){ return f(1,2); }' 'parameter declaration'
neg toomany  'int f(); int main(){ return f(1); }' 'too many arguments'
neg implfn   'int main(){ return g(); }' 'implicit declaration'
neg implint  'x = 1;
int main(){ return x; }' 'type specifier'
neg voidptr  'void f(){ void *p = 0; int *q = p; (void)q; }' 'explicit cast'
neg voidarg  'void f(int *q); void g(void *p){ f(p); }' 'explicit cast'
neg voidret  'int *f(void){ void *p = 0; return p; }' 'explicit cast'
neg strconst 'int main(){ char *s = "abc"; return s[0]; }' 'const'
neg enumint  'enum E { A, B }; int f(int x){ E e = x; return e; }' 'explicit cast'
neg enumothr 'enum E { A, B }; enum F { C = 5 }; int f(){ E e = C; return e; }' 'explicit cast'
neg vla      'void f(int n){ int a[n]; a[0]=1; }' 'variable length'
neg complit  'int main(){ int *p = (int[]){1,2}; return p[0]; }' 'compound literal'
neg fam      'struct S { int n; int a[]; }; int main(){ return sizeof(struct S); }' 'incomplete|flexible'
neg anonstr  'struct S { struct { int x; }; }; int main(){ S s; return s.x; }' 'anonymous struct'
neg restrict 'int f(int * restrict p); int main(){ int x; return f(&x); }' 'restrict'
neg regvar   'int main(){ register int x = 3; return x; }' 'register'
neg autovar  'int main(){ auto x = 3; return x; }' 'auto'
neg arrdesig 'int main(){ int a[3] = {[1] = 5}; return a[1]; }' 'array designators'
neg range    'int main(){ int a[3] = {[0 ... 1] = 5}; return a[0]; }' 'array designators|designator'
neg tentative 'int x; int x; int main(){ return x; }' 'redefinition'
neg conststr 'int f(const char *p){ char *s = p; return *s; }' 'const'

pos tvoid    'int f(); int main(){ return f(); } int f(){ return 7; }'
pos vpto     'int f(int *q){ void *r = q; return r != 0; }'
pos enumzero 'enum E { A, B }; int f(){ E e = 0; return e; }'
pos enumsame 'enum E { A, B }; int f(){ E e = B; E g = e; return g; }'
pos anonun   'struct S { union { int x; double y; }; }; int f(){ S s; s.x = 3; return s.x; }'
pos restrict2 'int f(int * __restrict p); int main(){ int x; return f(&x); }'
pos strconst2 'int main(){ const char *s = "abc"; return s[0]; }'
pos staticarr 'static int a[3]; int main(){ return a[0]; }'


neg gotoover  'void f(){ goto L; int x = 1; L: (void)x; }' 'crosses initialization'
neg gotocomp  'void f(){ void *p = 0; goto *p; }' 'computed goto'
pos gotook    'void f(int n){ if (n) goto L; { int x = 1; (void)x; } L: ; }'

echo "== $pass passed, $fail failed =="
