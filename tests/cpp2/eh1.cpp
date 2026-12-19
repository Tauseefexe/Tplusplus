int printf(const char *fmt, ...);
struct V { int x; V(int a) { x = a; } };
int f(int n) {
    if (n > 0) throw n * 10;
    return -1;
}
double g() { throw 2.5; }
int main() {
    int caught = 0;
    try { f(3); } catch (int e) { printf("int %d\n", e); caught = 1; }
    printf("c1=%d\n", caught);
    try { f(0); } catch (int e) { printf("bad %d\n", e); }
    printf("no-throw ok\n");
    try { g(); } catch (double d) { printf("dbl %g\n", d); }
    try { throw 7; } catch (...) { printf("any 7\n"); }
    try { throw V(42); } catch (V v) { printf("V %d\n", v.x); }
    try {
        try { throw 5; } catch (int e) { printf("inner %d\n", e); throw; }
    } catch (...) { printf("outer rethrow\n"); }
    printf("done\n");
    return 0;
}
