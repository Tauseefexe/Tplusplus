int printf(const char *fmt, ...);
namespace std {
    int f(int a, int b) { return a + b; }
    template<class T> T min2(T a, T b) { return a < b ? a : b; }
    template<class T> void sw(T &a, T &b) { T t; t = a; a = b; b = t; }
}
int main() {
    std::f(3, 7);
    printf("f ok\n");
    printf("min=%d\n", std::min2(3, 7));
    int x = 1, y = 2;
    std::sw(x, y);
    printf("sw %d %d\n", x, y);
    return 0;
}
