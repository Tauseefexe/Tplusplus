int printf(const char *fmt, ...);
int f(int x) { printf("f(int) %d\n", x); return x; }
double f(double x) { printf("f(double) %g\n", x); return x; }
int f(int x, int y) { printf("f(int,int) %d %d\n", x, y); return x + y; }
int g(int x) { return x * 2; }
double g(double x) { return x * 2; }
int main() {
    f(1); f(1.5); f(1, 2);
    printf("g(int)=%d\n", g(10));
    printf("g(double)=%g\n", g(1.25));
    return 0;
}
