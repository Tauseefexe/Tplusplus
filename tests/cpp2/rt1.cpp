int printf(const char *fmt, ...);
struct Animal {
    int v;
    virtual int speak() { return 0; }
    Animal(int a) { v = a; }
};
struct Dog : Animal {
    int w;
    Dog(int a) : Animal(a) { w = a * 2; }
    int speak() { return 42; }
};
int main() {
    printf("t(int)=%s\n", typeid(int).name());
    printf("t(dbl)=%s\n", typeid(double).name());
    printf("t(D)=%s\n", typeid(Dog).name());
    int x = 3;
    printf("t(x)=%s\n", typeid(x).name());
    printf("eq=%d\n", typeid(int) == typeid(x));
    printf("ne=%d\n", typeid(int) == typeid(double));
    Dog d(21);
    Animal *a = &d;
    Dog *dd = dynamic_cast<Dog*>(a);
    printf("dc=%d w=%d\n", dd != 0, dd ? dd->w : -1);
    Animal base(1);
    Animal *b = &base;
    Dog *no = dynamic_cast<Dog*>(b);
    printf("dc-null=%d\n", no == 0);
    printf("done\n");
    return 0;
}
