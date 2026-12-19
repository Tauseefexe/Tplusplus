/* T++ regression: code after try/catch must run even when a catch
   clause contains `return` (nocode_wanted leak, fixed in T++ 1.0.0). */
int printf(const char *, ...);
struct S {
    int v;
    S() { v = 41; }
    virtual int get() { return v + 1; }
};
int main() {
    S s;
    int x = s.get();
    try { if (x != 42) throw 1; }
    catch (int e) { printf("bad %d\n", e); return 1; }
    printf("eh2 ok %d\n", x);
    return 0;
}
