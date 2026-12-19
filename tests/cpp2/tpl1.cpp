int printf(const char *fmt, ...);
template<class T> T max2(T a, T b) { return a > b ? a : b; }
template<class T> T sum3(T a, T b, T c) { return a + b + c; }
int main() {
    printf("max2i=%d\n", max2(3, 7));
    printf("max2d=%g\n", max2(2.5, 1.5));
    printf("sum3=%d\n", sum3(1, 2, 3));
    printf("sum3d=%g\n", sum3(1.5, 2.5, 3.0));
    return 0;
}
