int printf(const char *fmt, ...);
template<class T> struct Box {
    T v;
    T get() { return v; }
    void set(T x) { v = x; }
};
template<class T> struct Pair {
    T a;
    T b;
    T sum() { return a + b; }
};
int main() {
    Box<int> b;
    b.set(41);
    printf("box=%d\n", b.get());
    Pair<double> p;
    p.a = 1.5; p.b = 2.25;
    printf("pair=%g\n", p.sum());
    return 0;
}
