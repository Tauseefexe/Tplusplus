/* T++ demo: real C++ classes on top of the Tiny C Compiler engine */
class Point {
public:
    int x;
    int y;

    Point(int a, int b) {
        x = a;
        y = b;
    }

    void setx(int v) { x = v; }
    int getx() { return x; }
    int gety() { return y; }
    int sum() { return x + y; }
};

int printf(const char *fmt, ...);

int main() {
    Point p(3, 4);
    printf("p = (%d, %d)\n", p.getx(), p.gety());
    p.setx(10);
    printf("p.sum() = %d\n", p.sum());

    Point q(20, 30);
    printf("q.sum() = %d\n", q.sum());
    return 0;
}
