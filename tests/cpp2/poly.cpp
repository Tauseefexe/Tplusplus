int printf(const char *fmt, ...);
struct B { int a; virtual int v() { return 1; } virtual int w() { return 10; } };
struct D : B { int b; int v() { return 2; } int w() { return 20; } };
int main() {
    B *x = new B; D *y = new D; B *p = y;
    printf("x.v=%d y.v=%d\n", x->v(), y->v());
    printf("x.w=%d y.w=%d\n", x->w(), y->w());
    y->a = 6; y->b = 7;
    printf("y.a=%d y.b=%d\n", y->a, y->b);
    D d2; B *dp = &d2;
    printf("d.v=%d\n", dp->v());
    delete x; delete y;
    printf("ok\n");
    return 0;
}
