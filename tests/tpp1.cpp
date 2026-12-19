/* T++ regression test: C++ classes (v1.0.0)
 *
 * Expected output:
 *   fields: 3 4
 *   methods: 3 4
 *   explicit: 3 4
 *   p = (3, 4)
 *   p.sum() = 14
 *   q.sum() = 50
 *   norm2=25.00
 *   after scale: 6.00 8.00 norm2=100.00
 *   ptr->scale: 25.00
 */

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

class Vec {
public:
    double x;
    double y;

    Vec(double a, double b) { this->x = a; this->y = b; }
    double getx() { return this->x; }
    double gety() { return this->y; }
    double norm2() { return x * x + y * y; }
    void scale(double k) { x = x * k; y = y * k; }
};

int printf(const char *fmt, ...);

int main() {
    /* ctor + unqualified member access in methods */
    Point p(3, 4);
    printf("fields: %d %d\n", p.x, p.y);
    printf("methods: %d %d\n", p.getx(), p.gety());

    /* explicit this-> (inside Vec's methods and ctor) */
    Vec w(3.0, 4.0);
    printf("explicit: %d %d\n", (int)w.getx(), (int)w.gety());

    /* method calls in expressions */
    printf("p = (%d, %d)\n", p.getx(), p.gety());
    p.setx(10);
    printf("p.sum() = %d\n", p.sum());

    Point q(20, 30);
    printf("q.sum() = %d\n", q.sum());

    /* float/double members and returns */
    printf("norm2=%.2f\n", w.norm2());
    w.scale(2.0);
    printf("after scale: %.2f %.2f norm2=%.2f\n", w.x, w.y, w.norm2());

    /* method calls through a pointer */
    Vec *vp = &w;
    vp->scale(0.5);
    printf("ptr->scale: %.2f\n", vp->norm2());
    return 0;
}
