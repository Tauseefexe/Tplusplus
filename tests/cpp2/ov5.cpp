int printf(const char *fmt, ...);
struct T {
    int x;
    T() { x = 0; printf("T()\n"); }
    T(int a) { x = a; printf("T(int) %d\n", a); }
    T(double d) { x = (int)d; printf("T(double) %g\n", d); }
};
int main() {
    T a; T b(7); T c(2.5);
    printf("a=%d b=%d c=%d\n", a.x, b.x, c.x);
    return 0;
}
