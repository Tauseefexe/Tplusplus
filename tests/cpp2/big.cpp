extern "C" int printf(const char *fmt, ...);

struct Base0 {
    int v;
    virtual int get() { return v; }
    Base0(int a) { v = a; }
};
struct Der0 : Base0 {
    int w;
    Der0(int a) : Base0(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box0 {
    T val;
public:
    Box0(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns0 {
    int f0(int a, int b) { return a + b; }
    template<class T> T mx0(T a, T b) { return a > b ? a : b; }
}

struct Base1 {
    int v;
    virtual int get() { return v; }
    Base1(int a) { v = a; }
};
struct Der1 : Base1 {
    int w;
    Der1(int a) : Base1(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box1 {
    T val;
public:
    Box1(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns1 {
    int f1(int a, int b) { return a + b; }
    template<class T> T mx1(T a, T b) { return a > b ? a : b; }
}

struct Base2 {
    int v;
    virtual int get() { return v; }
    Base2(int a) { v = a; }
};
struct Der2 : Base2 {
    int w;
    Der2(int a) : Base2(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box2 {
    T val;
public:
    Box2(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns2 {
    int f2(int a, int b) { return a + b; }
    template<class T> T mx2(T a, T b) { return a > b ? a : b; }
}

struct Base3 {
    int v;
    virtual int get() { return v; }
    Base3(int a) { v = a; }
};
struct Der3 : Base3 {
    int w;
    Der3(int a) : Base3(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box3 {
    T val;
public:
    Box3(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns3 {
    int f3(int a, int b) { return a + b; }
    template<class T> T mx3(T a, T b) { return a > b ? a : b; }
}

struct Base4 {
    int v;
    virtual int get() { return v; }
    Base4(int a) { v = a; }
};
struct Der4 : Base4 {
    int w;
    Der4(int a) : Base4(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box4 {
    T val;
public:
    Box4(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns4 {
    int f4(int a, int b) { return a + b; }
    template<class T> T mx4(T a, T b) { return a > b ? a : b; }
}

struct Base5 {
    int v;
    virtual int get() { return v; }
    Base5(int a) { v = a; }
};
struct Der5 : Base5 {
    int w;
    Der5(int a) : Base5(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box5 {
    T val;
public:
    Box5(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns5 {
    int f5(int a, int b) { return a + b; }
    template<class T> T mx5(T a, T b) { return a > b ? a : b; }
}

struct Base6 {
    int v;
    virtual int get() { return v; }
    Base6(int a) { v = a; }
};
struct Der6 : Base6 {
    int w;
    Der6(int a) : Base6(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box6 {
    T val;
public:
    Box6(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns6 {
    int f6(int a, int b) { return a + b; }
    template<class T> T mx6(T a, T b) { return a > b ? a : b; }
}

struct Base7 {
    int v;
    virtual int get() { return v; }
    Base7(int a) { v = a; }
};
struct Der7 : Base7 {
    int w;
    Der7(int a) : Base7(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box7 {
    T val;
public:
    Box7(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns7 {
    int f7(int a, int b) { return a + b; }
    template<class T> T mx7(T a, T b) { return a > b ? a : b; }
}

struct Base8 {
    int v;
    virtual int get() { return v; }
    Base8(int a) { v = a; }
};
struct Der8 : Base8 {
    int w;
    Der8(int a) : Base8(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box8 {
    T val;
public:
    Box8(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns8 {
    int f8(int a, int b) { return a + b; }
    template<class T> T mx8(T a, T b) { return a > b ? a : b; }
}

struct Base9 {
    int v;
    virtual int get() { return v; }
    Base9(int a) { v = a; }
};
struct Der9 : Base9 {
    int w;
    Der9(int a) : Base9(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box9 {
    T val;
public:
    Box9(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns9 {
    int f9(int a, int b) { return a + b; }
    template<class T> T mx9(T a, T b) { return a > b ? a : b; }
}

struct Base10 {
    int v;
    virtual int get() { return v; }
    Base10(int a) { v = a; }
};
struct Der10 : Base10 {
    int w;
    Der10(int a) : Base10(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box10 {
    T val;
public:
    Box10(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns10 {
    int f10(int a, int b) { return a + b; }
    template<class T> T mx10(T a, T b) { return a > b ? a : b; }
}

struct Base11 {
    int v;
    virtual int get() { return v; }
    Base11(int a) { v = a; }
};
struct Der11 : Base11 {
    int w;
    Der11(int a) : Base11(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box11 {
    T val;
public:
    Box11(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns11 {
    int f11(int a, int b) { return a + b; }
    template<class T> T mx11(T a, T b) { return a > b ? a : b; }
}

struct Base12 {
    int v;
    virtual int get() { return v; }
    Base12(int a) { v = a; }
};
struct Der12 : Base12 {
    int w;
    Der12(int a) : Base12(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box12 {
    T val;
public:
    Box12(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns12 {
    int f12(int a, int b) { return a + b; }
    template<class T> T mx12(T a, T b) { return a > b ? a : b; }
}

struct Base13 {
    int v;
    virtual int get() { return v; }
    Base13(int a) { v = a; }
};
struct Der13 : Base13 {
    int w;
    Der13(int a) : Base13(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box13 {
    T val;
public:
    Box13(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns13 {
    int f13(int a, int b) { return a + b; }
    template<class T> T mx13(T a, T b) { return a > b ? a : b; }
}

struct Base14 {
    int v;
    virtual int get() { return v; }
    Base14(int a) { v = a; }
};
struct Der14 : Base14 {
    int w;
    Der14(int a) : Base14(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box14 {
    T val;
public:
    Box14(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns14 {
    int f14(int a, int b) { return a + b; }
    template<class T> T mx14(T a, T b) { return a > b ? a : b; }
}

struct Base15 {
    int v;
    virtual int get() { return v; }
    Base15(int a) { v = a; }
};
struct Der15 : Base15 {
    int w;
    Der15(int a) : Base15(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box15 {
    T val;
public:
    Box15(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns15 {
    int f15(int a, int b) { return a + b; }
    template<class T> T mx15(T a, T b) { return a > b ? a : b; }
}

struct Base16 {
    int v;
    virtual int get() { return v; }
    Base16(int a) { v = a; }
};
struct Der16 : Base16 {
    int w;
    Der16(int a) : Base16(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box16 {
    T val;
public:
    Box16(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns16 {
    int f16(int a, int b) { return a + b; }
    template<class T> T mx16(T a, T b) { return a > b ? a : b; }
}

struct Base17 {
    int v;
    virtual int get() { return v; }
    Base17(int a) { v = a; }
};
struct Der17 : Base17 {
    int w;
    Der17(int a) : Base17(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box17 {
    T val;
public:
    Box17(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns17 {
    int f17(int a, int b) { return a + b; }
    template<class T> T mx17(T a, T b) { return a > b ? a : b; }
}

struct Base18 {
    int v;
    virtual int get() { return v; }
    Base18(int a) { v = a; }
};
struct Der18 : Base18 {
    int w;
    Der18(int a) : Base18(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box18 {
    T val;
public:
    Box18(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns18 {
    int f18(int a, int b) { return a + b; }
    template<class T> T mx18(T a, T b) { return a > b ? a : b; }
}

struct Base19 {
    int v;
    virtual int get() { return v; }
    Base19(int a) { v = a; }
};
struct Der19 : Base19 {
    int w;
    Der19(int a) : Base19(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box19 {
    T val;
public:
    Box19(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns19 {
    int f19(int a, int b) { return a + b; }
    template<class T> T mx19(T a, T b) { return a > b ? a : b; }
}

struct Base20 {
    int v;
    virtual int get() { return v; }
    Base20(int a) { v = a; }
};
struct Der20 : Base20 {
    int w;
    Der20(int a) : Base20(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box20 {
    T val;
public:
    Box20(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns20 {
    int f20(int a, int b) { return a + b; }
    template<class T> T mx20(T a, T b) { return a > b ? a : b; }
}

struct Base21 {
    int v;
    virtual int get() { return v; }
    Base21(int a) { v = a; }
};
struct Der21 : Base21 {
    int w;
    Der21(int a) : Base21(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box21 {
    T val;
public:
    Box21(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns21 {
    int f21(int a, int b) { return a + b; }
    template<class T> T mx21(T a, T b) { return a > b ? a : b; }
}

struct Base22 {
    int v;
    virtual int get() { return v; }
    Base22(int a) { v = a; }
};
struct Der22 : Base22 {
    int w;
    Der22(int a) : Base22(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box22 {
    T val;
public:
    Box22(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns22 {
    int f22(int a, int b) { return a + b; }
    template<class T> T mx22(T a, T b) { return a > b ? a : b; }
}

struct Base23 {
    int v;
    virtual int get() { return v; }
    Base23(int a) { v = a; }
};
struct Der23 : Base23 {
    int w;
    Der23(int a) : Base23(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box23 {
    T val;
public:
    Box23(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns23 {
    int f23(int a, int b) { return a + b; }
    template<class T> T mx23(T a, T b) { return a > b ? a : b; }
}

struct Base24 {
    int v;
    virtual int get() { return v; }
    Base24(int a) { v = a; }
};
struct Der24 : Base24 {
    int w;
    Der24(int a) : Base24(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box24 {
    T val;
public:
    Box24(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns24 {
    int f24(int a, int b) { return a + b; }
    template<class T> T mx24(T a, T b) { return a > b ? a : b; }
}

struct Base25 {
    int v;
    virtual int get() { return v; }
    Base25(int a) { v = a; }
};
struct Der25 : Base25 {
    int w;
    Der25(int a) : Base25(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box25 {
    T val;
public:
    Box25(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns25 {
    int f25(int a, int b) { return a + b; }
    template<class T> T mx25(T a, T b) { return a > b ? a : b; }
}

struct Base26 {
    int v;
    virtual int get() { return v; }
    Base26(int a) { v = a; }
};
struct Der26 : Base26 {
    int w;
    Der26(int a) : Base26(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box26 {
    T val;
public:
    Box26(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns26 {
    int f26(int a, int b) { return a + b; }
    template<class T> T mx26(T a, T b) { return a > b ? a : b; }
}

struct Base27 {
    int v;
    virtual int get() { return v; }
    Base27(int a) { v = a; }
};
struct Der27 : Base27 {
    int w;
    Der27(int a) : Base27(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box27 {
    T val;
public:
    Box27(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns27 {
    int f27(int a, int b) { return a + b; }
    template<class T> T mx27(T a, T b) { return a > b ? a : b; }
}

struct Base28 {
    int v;
    virtual int get() { return v; }
    Base28(int a) { v = a; }
};
struct Der28 : Base28 {
    int w;
    Der28(int a) : Base28(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box28 {
    T val;
public:
    Box28(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns28 {
    int f28(int a, int b) { return a + b; }
    template<class T> T mx28(T a, T b) { return a > b ? a : b; }
}

struct Base29 {
    int v;
    virtual int get() { return v; }
    Base29(int a) { v = a; }
};
struct Der29 : Base29 {
    int w;
    Der29(int a) : Base29(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box29 {
    T val;
public:
    Box29(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns29 {
    int f29(int a, int b) { return a + b; }
    template<class T> T mx29(T a, T b) { return a > b ? a : b; }
}

struct Base30 {
    int v;
    virtual int get() { return v; }
    Base30(int a) { v = a; }
};
struct Der30 : Base30 {
    int w;
    Der30(int a) : Base30(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box30 {
    T val;
public:
    Box30(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns30 {
    int f30(int a, int b) { return a + b; }
    template<class T> T mx30(T a, T b) { return a > b ? a : b; }
}

struct Base31 {
    int v;
    virtual int get() { return v; }
    Base31(int a) { v = a; }
};
struct Der31 : Base31 {
    int w;
    Der31(int a) : Base31(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box31 {
    T val;
public:
    Box31(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns31 {
    int f31(int a, int b) { return a + b; }
    template<class T> T mx31(T a, T b) { return a > b ? a : b; }
}

struct Base32 {
    int v;
    virtual int get() { return v; }
    Base32(int a) { v = a; }
};
struct Der32 : Base32 {
    int w;
    Der32(int a) : Base32(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box32 {
    T val;
public:
    Box32(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns32 {
    int f32(int a, int b) { return a + b; }
    template<class T> T mx32(T a, T b) { return a > b ? a : b; }
}

struct Base33 {
    int v;
    virtual int get() { return v; }
    Base33(int a) { v = a; }
};
struct Der33 : Base33 {
    int w;
    Der33(int a) : Base33(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box33 {
    T val;
public:
    Box33(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns33 {
    int f33(int a, int b) { return a + b; }
    template<class T> T mx33(T a, T b) { return a > b ? a : b; }
}

struct Base34 {
    int v;
    virtual int get() { return v; }
    Base34(int a) { v = a; }
};
struct Der34 : Base34 {
    int w;
    Der34(int a) : Base34(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box34 {
    T val;
public:
    Box34(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns34 {
    int f34(int a, int b) { return a + b; }
    template<class T> T mx34(T a, T b) { return a > b ? a : b; }
}

struct Base35 {
    int v;
    virtual int get() { return v; }
    Base35(int a) { v = a; }
};
struct Der35 : Base35 {
    int w;
    Der35(int a) : Base35(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box35 {
    T val;
public:
    Box35(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns35 {
    int f35(int a, int b) { return a + b; }
    template<class T> T mx35(T a, T b) { return a > b ? a : b; }
}

struct Base36 {
    int v;
    virtual int get() { return v; }
    Base36(int a) { v = a; }
};
struct Der36 : Base36 {
    int w;
    Der36(int a) : Base36(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box36 {
    T val;
public:
    Box36(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns36 {
    int f36(int a, int b) { return a + b; }
    template<class T> T mx36(T a, T b) { return a > b ? a : b; }
}

struct Base37 {
    int v;
    virtual int get() { return v; }
    Base37(int a) { v = a; }
};
struct Der37 : Base37 {
    int w;
    Der37(int a) : Base37(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box37 {
    T val;
public:
    Box37(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns37 {
    int f37(int a, int b) { return a + b; }
    template<class T> T mx37(T a, T b) { return a > b ? a : b; }
}

struct Base38 {
    int v;
    virtual int get() { return v; }
    Base38(int a) { v = a; }
};
struct Der38 : Base38 {
    int w;
    Der38(int a) : Base38(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box38 {
    T val;
public:
    Box38(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns38 {
    int f38(int a, int b) { return a + b; }
    template<class T> T mx38(T a, T b) { return a > b ? a : b; }
}

struct Base39 {
    int v;
    virtual int get() { return v; }
    Base39(int a) { v = a; }
};
struct Der39 : Base39 {
    int w;
    Der39(int a) : Base39(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box39 {
    T val;
public:
    Box39(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns39 {
    int f39(int a, int b) { return a + b; }
    template<class T> T mx39(T a, T b) { return a > b ? a : b; }
}

struct Base40 {
    int v;
    virtual int get() { return v; }
    Base40(int a) { v = a; }
};
struct Der40 : Base40 {
    int w;
    Der40(int a) : Base40(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box40 {
    T val;
public:
    Box40(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns40 {
    int f40(int a, int b) { return a + b; }
    template<class T> T mx40(T a, T b) { return a > b ? a : b; }
}

struct Base41 {
    int v;
    virtual int get() { return v; }
    Base41(int a) { v = a; }
};
struct Der41 : Base41 {
    int w;
    Der41(int a) : Base41(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box41 {
    T val;
public:
    Box41(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns41 {
    int f41(int a, int b) { return a + b; }
    template<class T> T mx41(T a, T b) { return a > b ? a : b; }
}

struct Base42 {
    int v;
    virtual int get() { return v; }
    Base42(int a) { v = a; }
};
struct Der42 : Base42 {
    int w;
    Der42(int a) : Base42(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box42 {
    T val;
public:
    Box42(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns42 {
    int f42(int a, int b) { return a + b; }
    template<class T> T mx42(T a, T b) { return a > b ? a : b; }
}

struct Base43 {
    int v;
    virtual int get() { return v; }
    Base43(int a) { v = a; }
};
struct Der43 : Base43 {
    int w;
    Der43(int a) : Base43(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box43 {
    T val;
public:
    Box43(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns43 {
    int f43(int a, int b) { return a + b; }
    template<class T> T mx43(T a, T b) { return a > b ? a : b; }
}

struct Base44 {
    int v;
    virtual int get() { return v; }
    Base44(int a) { v = a; }
};
struct Der44 : Base44 {
    int w;
    Der44(int a) : Base44(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box44 {
    T val;
public:
    Box44(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns44 {
    int f44(int a, int b) { return a + b; }
    template<class T> T mx44(T a, T b) { return a > b ? a : b; }
}

struct Base45 {
    int v;
    virtual int get() { return v; }
    Base45(int a) { v = a; }
};
struct Der45 : Base45 {
    int w;
    Der45(int a) : Base45(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box45 {
    T val;
public:
    Box45(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns45 {
    int f45(int a, int b) { return a + b; }
    template<class T> T mx45(T a, T b) { return a > b ? a : b; }
}

struct Base46 {
    int v;
    virtual int get() { return v; }
    Base46(int a) { v = a; }
};
struct Der46 : Base46 {
    int w;
    Der46(int a) : Base46(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box46 {
    T val;
public:
    Box46(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns46 {
    int f46(int a, int b) { return a + b; }
    template<class T> T mx46(T a, T b) { return a > b ? a : b; }
}

struct Base47 {
    int v;
    virtual int get() { return v; }
    Base47(int a) { v = a; }
};
struct Der47 : Base47 {
    int w;
    Der47(int a) : Base47(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box47 {
    T val;
public:
    Box47(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns47 {
    int f47(int a, int b) { return a + b; }
    template<class T> T mx47(T a, T b) { return a > b ? a : b; }
}

struct Base48 {
    int v;
    virtual int get() { return v; }
    Base48(int a) { v = a; }
};
struct Der48 : Base48 {
    int w;
    Der48(int a) : Base48(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box48 {
    T val;
public:
    Box48(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns48 {
    int f48(int a, int b) { return a + b; }
    template<class T> T mx48(T a, T b) { return a > b ? a : b; }
}

struct Base49 {
    int v;
    virtual int get() { return v; }
    Base49(int a) { v = a; }
};
struct Der49 : Base49 {
    int w;
    Der49(int a) : Base49(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box49 {
    T val;
public:
    Box49(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns49 {
    int f49(int a, int b) { return a + b; }
    template<class T> T mx49(T a, T b) { return a > b ? a : b; }
}

struct Base50 {
    int v;
    virtual int get() { return v; }
    Base50(int a) { v = a; }
};
struct Der50 : Base50 {
    int w;
    Der50(int a) : Base50(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box50 {
    T val;
public:
    Box50(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns50 {
    int f50(int a, int b) { return a + b; }
    template<class T> T mx50(T a, T b) { return a > b ? a : b; }
}

struct Base51 {
    int v;
    virtual int get() { return v; }
    Base51(int a) { v = a; }
};
struct Der51 : Base51 {
    int w;
    Der51(int a) : Base51(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box51 {
    T val;
public:
    Box51(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns51 {
    int f51(int a, int b) { return a + b; }
    template<class T> T mx51(T a, T b) { return a > b ? a : b; }
}

struct Base52 {
    int v;
    virtual int get() { return v; }
    Base52(int a) { v = a; }
};
struct Der52 : Base52 {
    int w;
    Der52(int a) : Base52(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box52 {
    T val;
public:
    Box52(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns52 {
    int f52(int a, int b) { return a + b; }
    template<class T> T mx52(T a, T b) { return a > b ? a : b; }
}

struct Base53 {
    int v;
    virtual int get() { return v; }
    Base53(int a) { v = a; }
};
struct Der53 : Base53 {
    int w;
    Der53(int a) : Base53(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box53 {
    T val;
public:
    Box53(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns53 {
    int f53(int a, int b) { return a + b; }
    template<class T> T mx53(T a, T b) { return a > b ? a : b; }
}

struct Base54 {
    int v;
    virtual int get() { return v; }
    Base54(int a) { v = a; }
};
struct Der54 : Base54 {
    int w;
    Der54(int a) : Base54(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box54 {
    T val;
public:
    Box54(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns54 {
    int f54(int a, int b) { return a + b; }
    template<class T> T mx54(T a, T b) { return a > b ? a : b; }
}

struct Base55 {
    int v;
    virtual int get() { return v; }
    Base55(int a) { v = a; }
};
struct Der55 : Base55 {
    int w;
    Der55(int a) : Base55(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box55 {
    T val;
public:
    Box55(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns55 {
    int f55(int a, int b) { return a + b; }
    template<class T> T mx55(T a, T b) { return a > b ? a : b; }
}

struct Base56 {
    int v;
    virtual int get() { return v; }
    Base56(int a) { v = a; }
};
struct Der56 : Base56 {
    int w;
    Der56(int a) : Base56(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box56 {
    T val;
public:
    Box56(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns56 {
    int f56(int a, int b) { return a + b; }
    template<class T> T mx56(T a, T b) { return a > b ? a : b; }
}

struct Base57 {
    int v;
    virtual int get() { return v; }
    Base57(int a) { v = a; }
};
struct Der57 : Base57 {
    int w;
    Der57(int a) : Base57(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box57 {
    T val;
public:
    Box57(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns57 {
    int f57(int a, int b) { return a + b; }
    template<class T> T mx57(T a, T b) { return a > b ? a : b; }
}

struct Base58 {
    int v;
    virtual int get() { return v; }
    Base58(int a) { v = a; }
};
struct Der58 : Base58 {
    int w;
    Der58(int a) : Base58(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box58 {
    T val;
public:
    Box58(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns58 {
    int f58(int a, int b) { return a + b; }
    template<class T> T mx58(T a, T b) { return a > b ? a : b; }
}

struct Base59 {
    int v;
    virtual int get() { return v; }
    Base59(int a) { v = a; }
};
struct Der59 : Base59 {
    int w;
    Der59(int a) : Base59(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box59 {
    T val;
public:
    Box59(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns59 {
    int f59(int a, int b) { return a + b; }
    template<class T> T mx59(T a, T b) { return a > b ? a : b; }
}

struct Base60 {
    int v;
    virtual int get() { return v; }
    Base60(int a) { v = a; }
};
struct Der60 : Base60 {
    int w;
    Der60(int a) : Base60(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box60 {
    T val;
public:
    Box60(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns60 {
    int f60(int a, int b) { return a + b; }
    template<class T> T mx60(T a, T b) { return a > b ? a : b; }
}

struct Base61 {
    int v;
    virtual int get() { return v; }
    Base61(int a) { v = a; }
};
struct Der61 : Base61 {
    int w;
    Der61(int a) : Base61(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box61 {
    T val;
public:
    Box61(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns61 {
    int f61(int a, int b) { return a + b; }
    template<class T> T mx61(T a, T b) { return a > b ? a : b; }
}

struct Base62 {
    int v;
    virtual int get() { return v; }
    Base62(int a) { v = a; }
};
struct Der62 : Base62 {
    int w;
    Der62(int a) : Base62(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box62 {
    T val;
public:
    Box62(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns62 {
    int f62(int a, int b) { return a + b; }
    template<class T> T mx62(T a, T b) { return a > b ? a : b; }
}

struct Base63 {
    int v;
    virtual int get() { return v; }
    Base63(int a) { v = a; }
};
struct Der63 : Base63 {
    int w;
    Der63(int a) : Base63(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box63 {
    T val;
public:
    Box63(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns63 {
    int f63(int a, int b) { return a + b; }
    template<class T> T mx63(T a, T b) { return a > b ? a : b; }
}

struct Base64 {
    int v;
    virtual int get() { return v; }
    Base64(int a) { v = a; }
};
struct Der64 : Base64 {
    int w;
    Der64(int a) : Base64(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box64 {
    T val;
public:
    Box64(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns64 {
    int f64(int a, int b) { return a + b; }
    template<class T> T mx64(T a, T b) { return a > b ? a : b; }
}

struct Base65 {
    int v;
    virtual int get() { return v; }
    Base65(int a) { v = a; }
};
struct Der65 : Base65 {
    int w;
    Der65(int a) : Base65(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box65 {
    T val;
public:
    Box65(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns65 {
    int f65(int a, int b) { return a + b; }
    template<class T> T mx65(T a, T b) { return a > b ? a : b; }
}

struct Base66 {
    int v;
    virtual int get() { return v; }
    Base66(int a) { v = a; }
};
struct Der66 : Base66 {
    int w;
    Der66(int a) : Base66(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box66 {
    T val;
public:
    Box66(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns66 {
    int f66(int a, int b) { return a + b; }
    template<class T> T mx66(T a, T b) { return a > b ? a : b; }
}

struct Base67 {
    int v;
    virtual int get() { return v; }
    Base67(int a) { v = a; }
};
struct Der67 : Base67 {
    int w;
    Der67(int a) : Base67(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box67 {
    T val;
public:
    Box67(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns67 {
    int f67(int a, int b) { return a + b; }
    template<class T> T mx67(T a, T b) { return a > b ? a : b; }
}

struct Base68 {
    int v;
    virtual int get() { return v; }
    Base68(int a) { v = a; }
};
struct Der68 : Base68 {
    int w;
    Der68(int a) : Base68(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box68 {
    T val;
public:
    Box68(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns68 {
    int f68(int a, int b) { return a + b; }
    template<class T> T mx68(T a, T b) { return a > b ? a : b; }
}

struct Base69 {
    int v;
    virtual int get() { return v; }
    Base69(int a) { v = a; }
};
struct Der69 : Base69 {
    int w;
    Der69(int a) : Base69(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box69 {
    T val;
public:
    Box69(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns69 {
    int f69(int a, int b) { return a + b; }
    template<class T> T mx69(T a, T b) { return a > b ? a : b; }
}

struct Base70 {
    int v;
    virtual int get() { return v; }
    Base70(int a) { v = a; }
};
struct Der70 : Base70 {
    int w;
    Der70(int a) : Base70(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box70 {
    T val;
public:
    Box70(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns70 {
    int f70(int a, int b) { return a + b; }
    template<class T> T mx70(T a, T b) { return a > b ? a : b; }
}

struct Base71 {
    int v;
    virtual int get() { return v; }
    Base71(int a) { v = a; }
};
struct Der71 : Base71 {
    int w;
    Der71(int a) : Base71(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box71 {
    T val;
public:
    Box71(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns71 {
    int f71(int a, int b) { return a + b; }
    template<class T> T mx71(T a, T b) { return a > b ? a : b; }
}

struct Base72 {
    int v;
    virtual int get() { return v; }
    Base72(int a) { v = a; }
};
struct Der72 : Base72 {
    int w;
    Der72(int a) : Base72(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box72 {
    T val;
public:
    Box72(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns72 {
    int f72(int a, int b) { return a + b; }
    template<class T> T mx72(T a, T b) { return a > b ? a : b; }
}

struct Base73 {
    int v;
    virtual int get() { return v; }
    Base73(int a) { v = a; }
};
struct Der73 : Base73 {
    int w;
    Der73(int a) : Base73(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box73 {
    T val;
public:
    Box73(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns73 {
    int f73(int a, int b) { return a + b; }
    template<class T> T mx73(T a, T b) { return a > b ? a : b; }
}

struct Base74 {
    int v;
    virtual int get() { return v; }
    Base74(int a) { v = a; }
};
struct Der74 : Base74 {
    int w;
    Der74(int a) : Base74(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box74 {
    T val;
public:
    Box74(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns74 {
    int f74(int a, int b) { return a + b; }
    template<class T> T mx74(T a, T b) { return a > b ? a : b; }
}

struct Base75 {
    int v;
    virtual int get() { return v; }
    Base75(int a) { v = a; }
};
struct Der75 : Base75 {
    int w;
    Der75(int a) : Base75(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box75 {
    T val;
public:
    Box75(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns75 {
    int f75(int a, int b) { return a + b; }
    template<class T> T mx75(T a, T b) { return a > b ? a : b; }
}

struct Base76 {
    int v;
    virtual int get() { return v; }
    Base76(int a) { v = a; }
};
struct Der76 : Base76 {
    int w;
    Der76(int a) : Base76(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box76 {
    T val;
public:
    Box76(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns76 {
    int f76(int a, int b) { return a + b; }
    template<class T> T mx76(T a, T b) { return a > b ? a : b; }
}

struct Base77 {
    int v;
    virtual int get() { return v; }
    Base77(int a) { v = a; }
};
struct Der77 : Base77 {
    int w;
    Der77(int a) : Base77(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box77 {
    T val;
public:
    Box77(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns77 {
    int f77(int a, int b) { return a + b; }
    template<class T> T mx77(T a, T b) { return a > b ? a : b; }
}

struct Base78 {
    int v;
    virtual int get() { return v; }
    Base78(int a) { v = a; }
};
struct Der78 : Base78 {
    int w;
    Der78(int a) : Base78(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box78 {
    T val;
public:
    Box78(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns78 {
    int f78(int a, int b) { return a + b; }
    template<class T> T mx78(T a, T b) { return a > b ? a : b; }
}

struct Base79 {
    int v;
    virtual int get() { return v; }
    Base79(int a) { v = a; }
};
struct Der79 : Base79 {
    int w;
    Der79(int a) : Base79(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box79 {
    T val;
public:
    Box79(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns79 {
    int f79(int a, int b) { return a + b; }
    template<class T> T mx79(T a, T b) { return a > b ? a : b; }
}

struct Base80 {
    int v;
    virtual int get() { return v; }
    Base80(int a) { v = a; }
};
struct Der80 : Base80 {
    int w;
    Der80(int a) : Base80(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box80 {
    T val;
public:
    Box80(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns80 {
    int f80(int a, int b) { return a + b; }
    template<class T> T mx80(T a, T b) { return a > b ? a : b; }
}

struct Base81 {
    int v;
    virtual int get() { return v; }
    Base81(int a) { v = a; }
};
struct Der81 : Base81 {
    int w;
    Der81(int a) : Base81(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box81 {
    T val;
public:
    Box81(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns81 {
    int f81(int a, int b) { return a + b; }
    template<class T> T mx81(T a, T b) { return a > b ? a : b; }
}

struct Base82 {
    int v;
    virtual int get() { return v; }
    Base82(int a) { v = a; }
};
struct Der82 : Base82 {
    int w;
    Der82(int a) : Base82(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box82 {
    T val;
public:
    Box82(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns82 {
    int f82(int a, int b) { return a + b; }
    template<class T> T mx82(T a, T b) { return a > b ? a : b; }
}

struct Base83 {
    int v;
    virtual int get() { return v; }
    Base83(int a) { v = a; }
};
struct Der83 : Base83 {
    int w;
    Der83(int a) : Base83(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box83 {
    T val;
public:
    Box83(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns83 {
    int f83(int a, int b) { return a + b; }
    template<class T> T mx83(T a, T b) { return a > b ? a : b; }
}

struct Base84 {
    int v;
    virtual int get() { return v; }
    Base84(int a) { v = a; }
};
struct Der84 : Base84 {
    int w;
    Der84(int a) : Base84(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box84 {
    T val;
public:
    Box84(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns84 {
    int f84(int a, int b) { return a + b; }
    template<class T> T mx84(T a, T b) { return a > b ? a : b; }
}

struct Base85 {
    int v;
    virtual int get() { return v; }
    Base85(int a) { v = a; }
};
struct Der85 : Base85 {
    int w;
    Der85(int a) : Base85(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box85 {
    T val;
public:
    Box85(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns85 {
    int f85(int a, int b) { return a + b; }
    template<class T> T mx85(T a, T b) { return a > b ? a : b; }
}

struct Base86 {
    int v;
    virtual int get() { return v; }
    Base86(int a) { v = a; }
};
struct Der86 : Base86 {
    int w;
    Der86(int a) : Base86(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box86 {
    T val;
public:
    Box86(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns86 {
    int f86(int a, int b) { return a + b; }
    template<class T> T mx86(T a, T b) { return a > b ? a : b; }
}

struct Base87 {
    int v;
    virtual int get() { return v; }
    Base87(int a) { v = a; }
};
struct Der87 : Base87 {
    int w;
    Der87(int a) : Base87(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box87 {
    T val;
public:
    Box87(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns87 {
    int f87(int a, int b) { return a + b; }
    template<class T> T mx87(T a, T b) { return a > b ? a : b; }
}

struct Base88 {
    int v;
    virtual int get() { return v; }
    Base88(int a) { v = a; }
};
struct Der88 : Base88 {
    int w;
    Der88(int a) : Base88(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box88 {
    T val;
public:
    Box88(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns88 {
    int f88(int a, int b) { return a + b; }
    template<class T> T mx88(T a, T b) { return a > b ? a : b; }
}

struct Base89 {
    int v;
    virtual int get() { return v; }
    Base89(int a) { v = a; }
};
struct Der89 : Base89 {
    int w;
    Der89(int a) : Base89(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box89 {
    T val;
public:
    Box89(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns89 {
    int f89(int a, int b) { return a + b; }
    template<class T> T mx89(T a, T b) { return a > b ? a : b; }
}

struct Base90 {
    int v;
    virtual int get() { return v; }
    Base90(int a) { v = a; }
};
struct Der90 : Base90 {
    int w;
    Der90(int a) : Base90(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box90 {
    T val;
public:
    Box90(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns90 {
    int f90(int a, int b) { return a + b; }
    template<class T> T mx90(T a, T b) { return a > b ? a : b; }
}

struct Base91 {
    int v;
    virtual int get() { return v; }
    Base91(int a) { v = a; }
};
struct Der91 : Base91 {
    int w;
    Der91(int a) : Base91(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box91 {
    T val;
public:
    Box91(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns91 {
    int f91(int a, int b) { return a + b; }
    template<class T> T mx91(T a, T b) { return a > b ? a : b; }
}

struct Base92 {
    int v;
    virtual int get() { return v; }
    Base92(int a) { v = a; }
};
struct Der92 : Base92 {
    int w;
    Der92(int a) : Base92(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box92 {
    T val;
public:
    Box92(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns92 {
    int f92(int a, int b) { return a + b; }
    template<class T> T mx92(T a, T b) { return a > b ? a : b; }
}

struct Base93 {
    int v;
    virtual int get() { return v; }
    Base93(int a) { v = a; }
};
struct Der93 : Base93 {
    int w;
    Der93(int a) : Base93(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box93 {
    T val;
public:
    Box93(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns93 {
    int f93(int a, int b) { return a + b; }
    template<class T> T mx93(T a, T b) { return a > b ? a : b; }
}

struct Base94 {
    int v;
    virtual int get() { return v; }
    Base94(int a) { v = a; }
};
struct Der94 : Base94 {
    int w;
    Der94(int a) : Base94(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box94 {
    T val;
public:
    Box94(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns94 {
    int f94(int a, int b) { return a + b; }
    template<class T> T mx94(T a, T b) { return a > b ? a : b; }
}

struct Base95 {
    int v;
    virtual int get() { return v; }
    Base95(int a) { v = a; }
};
struct Der95 : Base95 {
    int w;
    Der95(int a) : Base95(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box95 {
    T val;
public:
    Box95(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns95 {
    int f95(int a, int b) { return a + b; }
    template<class T> T mx95(T a, T b) { return a > b ? a : b; }
}

struct Base96 {
    int v;
    virtual int get() { return v; }
    Base96(int a) { v = a; }
};
struct Der96 : Base96 {
    int w;
    Der96(int a) : Base96(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box96 {
    T val;
public:
    Box96(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns96 {
    int f96(int a, int b) { return a + b; }
    template<class T> T mx96(T a, T b) { return a > b ? a : b; }
}

struct Base97 {
    int v;
    virtual int get() { return v; }
    Base97(int a) { v = a; }
};
struct Der97 : Base97 {
    int w;
    Der97(int a) : Base97(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box97 {
    T val;
public:
    Box97(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns97 {
    int f97(int a, int b) { return a + b; }
    template<class T> T mx97(T a, T b) { return a > b ? a : b; }
}

struct Base98 {
    int v;
    virtual int get() { return v; }
    Base98(int a) { v = a; }
};
struct Der98 : Base98 {
    int w;
    Der98(int a) : Base98(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box98 {
    T val;
public:
    Box98(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns98 {
    int f98(int a, int b) { return a + b; }
    template<class T> T mx98(T a, T b) { return a > b ? a : b; }
}

struct Base99 {
    int v;
    virtual int get() { return v; }
    Base99(int a) { v = a; }
};
struct Der99 : Base99 {
    int w;
    Der99(int a) : Base99(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box99 {
    T val;
public:
    Box99(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns99 {
    int f99(int a, int b) { return a + b; }
    template<class T> T mx99(T a, T b) { return a > b ? a : b; }
}

struct Base100 {
    int v;
    virtual int get() { return v; }
    Base100(int a) { v = a; }
};
struct Der100 : Base100 {
    int w;
    Der100(int a) : Base100(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box100 {
    T val;
public:
    Box100(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns100 {
    int f100(int a, int b) { return a + b; }
    template<class T> T mx100(T a, T b) { return a > b ? a : b; }
}

struct Base101 {
    int v;
    virtual int get() { return v; }
    Base101(int a) { v = a; }
};
struct Der101 : Base101 {
    int w;
    Der101(int a) : Base101(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box101 {
    T val;
public:
    Box101(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns101 {
    int f101(int a, int b) { return a + b; }
    template<class T> T mx101(T a, T b) { return a > b ? a : b; }
}

struct Base102 {
    int v;
    virtual int get() { return v; }
    Base102(int a) { v = a; }
};
struct Der102 : Base102 {
    int w;
    Der102(int a) : Base102(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box102 {
    T val;
public:
    Box102(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns102 {
    int f102(int a, int b) { return a + b; }
    template<class T> T mx102(T a, T b) { return a > b ? a : b; }
}

struct Base103 {
    int v;
    virtual int get() { return v; }
    Base103(int a) { v = a; }
};
struct Der103 : Base103 {
    int w;
    Der103(int a) : Base103(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box103 {
    T val;
public:
    Box103(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns103 {
    int f103(int a, int b) { return a + b; }
    template<class T> T mx103(T a, T b) { return a > b ? a : b; }
}

struct Base104 {
    int v;
    virtual int get() { return v; }
    Base104(int a) { v = a; }
};
struct Der104 : Base104 {
    int w;
    Der104(int a) : Base104(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box104 {
    T val;
public:
    Box104(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns104 {
    int f104(int a, int b) { return a + b; }
    template<class T> T mx104(T a, T b) { return a > b ? a : b; }
}

struct Base105 {
    int v;
    virtual int get() { return v; }
    Base105(int a) { v = a; }
};
struct Der105 : Base105 {
    int w;
    Der105(int a) : Base105(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box105 {
    T val;
public:
    Box105(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns105 {
    int f105(int a, int b) { return a + b; }
    template<class T> T mx105(T a, T b) { return a > b ? a : b; }
}

struct Base106 {
    int v;
    virtual int get() { return v; }
    Base106(int a) { v = a; }
};
struct Der106 : Base106 {
    int w;
    Der106(int a) : Base106(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box106 {
    T val;
public:
    Box106(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns106 {
    int f106(int a, int b) { return a + b; }
    template<class T> T mx106(T a, T b) { return a > b ? a : b; }
}

struct Base107 {
    int v;
    virtual int get() { return v; }
    Base107(int a) { v = a; }
};
struct Der107 : Base107 {
    int w;
    Der107(int a) : Base107(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box107 {
    T val;
public:
    Box107(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns107 {
    int f107(int a, int b) { return a + b; }
    template<class T> T mx107(T a, T b) { return a > b ? a : b; }
}

struct Base108 {
    int v;
    virtual int get() { return v; }
    Base108(int a) { v = a; }
};
struct Der108 : Base108 {
    int w;
    Der108(int a) : Base108(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box108 {
    T val;
public:
    Box108(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns108 {
    int f108(int a, int b) { return a + b; }
    template<class T> T mx108(T a, T b) { return a > b ? a : b; }
}

struct Base109 {
    int v;
    virtual int get() { return v; }
    Base109(int a) { v = a; }
};
struct Der109 : Base109 {
    int w;
    Der109(int a) : Base109(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box109 {
    T val;
public:
    Box109(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns109 {
    int f109(int a, int b) { return a + b; }
    template<class T> T mx109(T a, T b) { return a > b ? a : b; }
}

struct Base110 {
    int v;
    virtual int get() { return v; }
    Base110(int a) { v = a; }
};
struct Der110 : Base110 {
    int w;
    Der110(int a) : Base110(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box110 {
    T val;
public:
    Box110(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns110 {
    int f110(int a, int b) { return a + b; }
    template<class T> T mx110(T a, T b) { return a > b ? a : b; }
}

struct Base111 {
    int v;
    virtual int get() { return v; }
    Base111(int a) { v = a; }
};
struct Der111 : Base111 {
    int w;
    Der111(int a) : Base111(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box111 {
    T val;
public:
    Box111(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns111 {
    int f111(int a, int b) { return a + b; }
    template<class T> T mx111(T a, T b) { return a > b ? a : b; }
}

struct Base112 {
    int v;
    virtual int get() { return v; }
    Base112(int a) { v = a; }
};
struct Der112 : Base112 {
    int w;
    Der112(int a) : Base112(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box112 {
    T val;
public:
    Box112(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns112 {
    int f112(int a, int b) { return a + b; }
    template<class T> T mx112(T a, T b) { return a > b ? a : b; }
}

struct Base113 {
    int v;
    virtual int get() { return v; }
    Base113(int a) { v = a; }
};
struct Der113 : Base113 {
    int w;
    Der113(int a) : Base113(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box113 {
    T val;
public:
    Box113(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns113 {
    int f113(int a, int b) { return a + b; }
    template<class T> T mx113(T a, T b) { return a > b ? a : b; }
}

struct Base114 {
    int v;
    virtual int get() { return v; }
    Base114(int a) { v = a; }
};
struct Der114 : Base114 {
    int w;
    Der114(int a) : Base114(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box114 {
    T val;
public:
    Box114(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns114 {
    int f114(int a, int b) { return a + b; }
    template<class T> T mx114(T a, T b) { return a > b ? a : b; }
}

struct Base115 {
    int v;
    virtual int get() { return v; }
    Base115(int a) { v = a; }
};
struct Der115 : Base115 {
    int w;
    Der115(int a) : Base115(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box115 {
    T val;
public:
    Box115(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns115 {
    int f115(int a, int b) { return a + b; }
    template<class T> T mx115(T a, T b) { return a > b ? a : b; }
}

struct Base116 {
    int v;
    virtual int get() { return v; }
    Base116(int a) { v = a; }
};
struct Der116 : Base116 {
    int w;
    Der116(int a) : Base116(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box116 {
    T val;
public:
    Box116(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns116 {
    int f116(int a, int b) { return a + b; }
    template<class T> T mx116(T a, T b) { return a > b ? a : b; }
}

struct Base117 {
    int v;
    virtual int get() { return v; }
    Base117(int a) { v = a; }
};
struct Der117 : Base117 {
    int w;
    Der117(int a) : Base117(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box117 {
    T val;
public:
    Box117(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns117 {
    int f117(int a, int b) { return a + b; }
    template<class T> T mx117(T a, T b) { return a > b ? a : b; }
}

struct Base118 {
    int v;
    virtual int get() { return v; }
    Base118(int a) { v = a; }
};
struct Der118 : Base118 {
    int w;
    Der118(int a) : Base118(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box118 {
    T val;
public:
    Box118(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns118 {
    int f118(int a, int b) { return a + b; }
    template<class T> T mx118(T a, T b) { return a > b ? a : b; }
}

struct Base119 {
    int v;
    virtual int get() { return v; }
    Base119(int a) { v = a; }
};
struct Der119 : Base119 {
    int w;
    Der119(int a) : Base119(a) { w = a * 2; }
    int get() { return w; }
};
template<class T> class Box119 {
    T val;
public:
    Box119(T x) { val = x; }
    T get() { return val; }
    void set(T x) { val = x; }
};
namespace ns119 {
    int f119(int a, int b) { return a + b; }
    template<class T> T mx119(T a, T b) { return a > b ? a : b; }
}

int main() {
    long sum = 0;
    Der0 d0(0);
    sum += d0.get();
    Box0<int> b0(0);
    sum += b0.get();
    sum += ns0::f0(0, 1);
    sum += ns0::mx0(0, 1);
    try { if (0 % 100 == 99) throw d0; }
    catch (Der0 x) { sum += x.w; }
    Der1 d1(1);
    sum += d1.get();
    Box1<int> b1(1);
    sum += b1.get();
    sum += ns1::f1(1, 1);
    sum += ns1::mx1(1, 1);
    try { if (1 % 100 == 99) throw d1; }
    catch (Der1 x) { sum += x.w; }
    Der2 d2(2);
    sum += d2.get();
    Box2<int> b2(2);
    sum += b2.get();
    sum += ns2::f2(2, 1);
    sum += ns2::mx2(2, 1);
    try { if (2 % 100 == 99) throw d2; }
    catch (Der2 x) { sum += x.w; }
    Der3 d3(3);
    sum += d3.get();
    Box3<int> b3(3);
    sum += b3.get();
    sum += ns3::f3(3, 1);
    sum += ns3::mx3(3, 1);
    try { if (3 % 100 == 99) throw d3; }
    catch (Der3 x) { sum += x.w; }
    Der4 d4(4);
    sum += d4.get();
    Box4<int> b4(4);
    sum += b4.get();
    sum += ns4::f4(4, 1);
    sum += ns4::mx4(4, 1);
    try { if (4 % 100 == 99) throw d4; }
    catch (Der4 x) { sum += x.w; }
    Der5 d5(5);
    sum += d5.get();
    Box5<int> b5(5);
    sum += b5.get();
    sum += ns5::f5(5, 1);
    sum += ns5::mx5(5, 1);
    try { if (5 % 100 == 99) throw d5; }
    catch (Der5 x) { sum += x.w; }
    Der6 d6(6);
    sum += d6.get();
    Box6<int> b6(6);
    sum += b6.get();
    sum += ns6::f6(6, 1);
    sum += ns6::mx6(6, 1);
    try { if (6 % 100 == 99) throw d6; }
    catch (Der6 x) { sum += x.w; }
    Der7 d7(7);
    sum += d7.get();
    Box7<int> b7(7);
    sum += b7.get();
    sum += ns7::f7(7, 1);
    sum += ns7::mx7(7, 1);
    try { if (7 % 100 == 99) throw d7; }
    catch (Der7 x) { sum += x.w; }
    Der8 d8(8);
    sum += d8.get();
    Box8<int> b8(8);
    sum += b8.get();
    sum += ns8::f8(8, 1);
    sum += ns8::mx8(8, 1);
    try { if (8 % 100 == 99) throw d8; }
    catch (Der8 x) { sum += x.w; }
    Der9 d9(9);
    sum += d9.get();
    Box9<int> b9(9);
    sum += b9.get();
    sum += ns9::f9(9, 1);
    sum += ns9::mx9(9, 1);
    try { if (9 % 100 == 99) throw d9; }
    catch (Der9 x) { sum += x.w; }
    Der10 d10(10);
    sum += d10.get();
    Box10<int> b10(10);
    sum += b10.get();
    sum += ns10::f10(10, 1);
    sum += ns10::mx10(10, 1);
    try { if (10 % 100 == 99) throw d10; }
    catch (Der10 x) { sum += x.w; }
    Der11 d11(11);
    sum += d11.get();
    Box11<int> b11(11);
    sum += b11.get();
    sum += ns11::f11(11, 1);
    sum += ns11::mx11(11, 1);
    try { if (11 % 100 == 99) throw d11; }
    catch (Der11 x) { sum += x.w; }
    Der12 d12(12);
    sum += d12.get();
    Box12<int> b12(12);
    sum += b12.get();
    sum += ns12::f12(12, 1);
    sum += ns12::mx12(12, 1);
    try { if (12 % 100 == 99) throw d12; }
    catch (Der12 x) { sum += x.w; }
    Der13 d13(13);
    sum += d13.get();
    Box13<int> b13(13);
    sum += b13.get();
    sum += ns13::f13(13, 1);
    sum += ns13::mx13(13, 1);
    try { if (13 % 100 == 99) throw d13; }
    catch (Der13 x) { sum += x.w; }
    Der14 d14(14);
    sum += d14.get();
    Box14<int> b14(14);
    sum += b14.get();
    sum += ns14::f14(14, 1);
    sum += ns14::mx14(14, 1);
    try { if (14 % 100 == 99) throw d14; }
    catch (Der14 x) { sum += x.w; }
    Der15 d15(15);
    sum += d15.get();
    Box15<int> b15(15);
    sum += b15.get();
    sum += ns15::f15(15, 1);
    sum += ns15::mx15(15, 1);
    try { if (15 % 100 == 99) throw d15; }
    catch (Der15 x) { sum += x.w; }
    Der16 d16(16);
    sum += d16.get();
    Box16<int> b16(16);
    sum += b16.get();
    sum += ns16::f16(16, 1);
    sum += ns16::mx16(16, 1);
    try { if (16 % 100 == 99) throw d16; }
    catch (Der16 x) { sum += x.w; }
    Der17 d17(17);
    sum += d17.get();
    Box17<int> b17(17);
    sum += b17.get();
    sum += ns17::f17(17, 1);
    sum += ns17::mx17(17, 1);
    try { if (17 % 100 == 99) throw d17; }
    catch (Der17 x) { sum += x.w; }
    Der18 d18(18);
    sum += d18.get();
    Box18<int> b18(18);
    sum += b18.get();
    sum += ns18::f18(18, 1);
    sum += ns18::mx18(18, 1);
    try { if (18 % 100 == 99) throw d18; }
    catch (Der18 x) { sum += x.w; }
    Der19 d19(19);
    sum += d19.get();
    Box19<int> b19(19);
    sum += b19.get();
    sum += ns19::f19(19, 1);
    sum += ns19::mx19(19, 1);
    try { if (19 % 100 == 99) throw d19; }
    catch (Der19 x) { sum += x.w; }
    Der20 d20(20);
    sum += d20.get();
    Box20<int> b20(20);
    sum += b20.get();
    sum += ns20::f20(20, 1);
    sum += ns20::mx20(20, 1);
    try { if (20 % 100 == 99) throw d20; }
    catch (Der20 x) { sum += x.w; }
    Der21 d21(21);
    sum += d21.get();
    Box21<int> b21(21);
    sum += b21.get();
    sum += ns21::f21(21, 1);
    sum += ns21::mx21(21, 1);
    try { if (21 % 100 == 99) throw d21; }
    catch (Der21 x) { sum += x.w; }
    Der22 d22(22);
    sum += d22.get();
    Box22<int> b22(22);
    sum += b22.get();
    sum += ns22::f22(22, 1);
    sum += ns22::mx22(22, 1);
    try { if (22 % 100 == 99) throw d22; }
    catch (Der22 x) { sum += x.w; }
    Der23 d23(23);
    sum += d23.get();
    Box23<int> b23(23);
    sum += b23.get();
    sum += ns23::f23(23, 1);
    sum += ns23::mx23(23, 1);
    try { if (23 % 100 == 99) throw d23; }
    catch (Der23 x) { sum += x.w; }
    Der24 d24(24);
    sum += d24.get();
    Box24<int> b24(24);
    sum += b24.get();
    sum += ns24::f24(24, 1);
    sum += ns24::mx24(24, 1);
    try { if (24 % 100 == 99) throw d24; }
    catch (Der24 x) { sum += x.w; }
    Der25 d25(25);
    sum += d25.get();
    Box25<int> b25(25);
    sum += b25.get();
    sum += ns25::f25(25, 1);
    sum += ns25::mx25(25, 1);
    try { if (25 % 100 == 99) throw d25; }
    catch (Der25 x) { sum += x.w; }
    Der26 d26(26);
    sum += d26.get();
    Box26<int> b26(26);
    sum += b26.get();
    sum += ns26::f26(26, 1);
    sum += ns26::mx26(26, 1);
    try { if (26 % 100 == 99) throw d26; }
    catch (Der26 x) { sum += x.w; }
    Der27 d27(27);
    sum += d27.get();
    Box27<int> b27(27);
    sum += b27.get();
    sum += ns27::f27(27, 1);
    sum += ns27::mx27(27, 1);
    try { if (27 % 100 == 99) throw d27; }
    catch (Der27 x) { sum += x.w; }
    Der28 d28(28);
    sum += d28.get();
    Box28<int> b28(28);
    sum += b28.get();
    sum += ns28::f28(28, 1);
    sum += ns28::mx28(28, 1);
    try { if (28 % 100 == 99) throw d28; }
    catch (Der28 x) { sum += x.w; }
    Der29 d29(29);
    sum += d29.get();
    Box29<int> b29(29);
    sum += b29.get();
    sum += ns29::f29(29, 1);
    sum += ns29::mx29(29, 1);
    try { if (29 % 100 == 99) throw d29; }
    catch (Der29 x) { sum += x.w; }
    Der30 d30(30);
    sum += d30.get();
    Box30<int> b30(30);
    sum += b30.get();
    sum += ns30::f30(30, 1);
    sum += ns30::mx30(30, 1);
    try { if (30 % 100 == 99) throw d30; }
    catch (Der30 x) { sum += x.w; }
    Der31 d31(31);
    sum += d31.get();
    Box31<int> b31(31);
    sum += b31.get();
    sum += ns31::f31(31, 1);
    sum += ns31::mx31(31, 1);
    try { if (31 % 100 == 99) throw d31; }
    catch (Der31 x) { sum += x.w; }
    Der32 d32(32);
    sum += d32.get();
    Box32<int> b32(32);
    sum += b32.get();
    sum += ns32::f32(32, 1);
    sum += ns32::mx32(32, 1);
    try { if (32 % 100 == 99) throw d32; }
    catch (Der32 x) { sum += x.w; }
    Der33 d33(33);
    sum += d33.get();
    Box33<int> b33(33);
    sum += b33.get();
    sum += ns33::f33(33, 1);
    sum += ns33::mx33(33, 1);
    try { if (33 % 100 == 99) throw d33; }
    catch (Der33 x) { sum += x.w; }
    Der34 d34(34);
    sum += d34.get();
    Box34<int> b34(34);
    sum += b34.get();
    sum += ns34::f34(34, 1);
    sum += ns34::mx34(34, 1);
    try { if (34 % 100 == 99) throw d34; }
    catch (Der34 x) { sum += x.w; }
    Der35 d35(35);
    sum += d35.get();
    Box35<int> b35(35);
    sum += b35.get();
    sum += ns35::f35(35, 1);
    sum += ns35::mx35(35, 1);
    try { if (35 % 100 == 99) throw d35; }
    catch (Der35 x) { sum += x.w; }
    Der36 d36(36);
    sum += d36.get();
    Box36<int> b36(36);
    sum += b36.get();
    sum += ns36::f36(36, 1);
    sum += ns36::mx36(36, 1);
    try { if (36 % 100 == 99) throw d36; }
    catch (Der36 x) { sum += x.w; }
    Der37 d37(37);
    sum += d37.get();
    Box37<int> b37(37);
    sum += b37.get();
    sum += ns37::f37(37, 1);
    sum += ns37::mx37(37, 1);
    try { if (37 % 100 == 99) throw d37; }
    catch (Der37 x) { sum += x.w; }
    Der38 d38(38);
    sum += d38.get();
    Box38<int> b38(38);
    sum += b38.get();
    sum += ns38::f38(38, 1);
    sum += ns38::mx38(38, 1);
    try { if (38 % 100 == 99) throw d38; }
    catch (Der38 x) { sum += x.w; }
    Der39 d39(39);
    sum += d39.get();
    Box39<int> b39(39);
    sum += b39.get();
    sum += ns39::f39(39, 1);
    sum += ns39::mx39(39, 1);
    try { if (39 % 100 == 99) throw d39; }
    catch (Der39 x) { sum += x.w; }
    Der40 d40(40);
    sum += d40.get();
    Box40<int> b40(40);
    sum += b40.get();
    sum += ns40::f40(40, 1);
    sum += ns40::mx40(40, 1);
    try { if (40 % 100 == 99) throw d40; }
    catch (Der40 x) { sum += x.w; }
    Der41 d41(41);
    sum += d41.get();
    Box41<int> b41(41);
    sum += b41.get();
    sum += ns41::f41(41, 1);
    sum += ns41::mx41(41, 1);
    try { if (41 % 100 == 99) throw d41; }
    catch (Der41 x) { sum += x.w; }
    Der42 d42(42);
    sum += d42.get();
    Box42<int> b42(42);
    sum += b42.get();
    sum += ns42::f42(42, 1);
    sum += ns42::mx42(42, 1);
    try { if (42 % 100 == 99) throw d42; }
    catch (Der42 x) { sum += x.w; }
    Der43 d43(43);
    sum += d43.get();
    Box43<int> b43(43);
    sum += b43.get();
    sum += ns43::f43(43, 1);
    sum += ns43::mx43(43, 1);
    try { if (43 % 100 == 99) throw d43; }
    catch (Der43 x) { sum += x.w; }
    Der44 d44(44);
    sum += d44.get();
    Box44<int> b44(44);
    sum += b44.get();
    sum += ns44::f44(44, 1);
    sum += ns44::mx44(44, 1);
    try { if (44 % 100 == 99) throw d44; }
    catch (Der44 x) { sum += x.w; }
    Der45 d45(45);
    sum += d45.get();
    Box45<int> b45(45);
    sum += b45.get();
    sum += ns45::f45(45, 1);
    sum += ns45::mx45(45, 1);
    try { if (45 % 100 == 99) throw d45; }
    catch (Der45 x) { sum += x.w; }
    Der46 d46(46);
    sum += d46.get();
    Box46<int> b46(46);
    sum += b46.get();
    sum += ns46::f46(46, 1);
    sum += ns46::mx46(46, 1);
    try { if (46 % 100 == 99) throw d46; }
    catch (Der46 x) { sum += x.w; }
    Der47 d47(47);
    sum += d47.get();
    Box47<int> b47(47);
    sum += b47.get();
    sum += ns47::f47(47, 1);
    sum += ns47::mx47(47, 1);
    try { if (47 % 100 == 99) throw d47; }
    catch (Der47 x) { sum += x.w; }
    Der48 d48(48);
    sum += d48.get();
    Box48<int> b48(48);
    sum += b48.get();
    sum += ns48::f48(48, 1);
    sum += ns48::mx48(48, 1);
    try { if (48 % 100 == 99) throw d48; }
    catch (Der48 x) { sum += x.w; }
    Der49 d49(49);
    sum += d49.get();
    Box49<int> b49(49);
    sum += b49.get();
    sum += ns49::f49(49, 1);
    sum += ns49::mx49(49, 1);
    try { if (49 % 100 == 99) throw d49; }
    catch (Der49 x) { sum += x.w; }
    Der50 d50(50);
    sum += d50.get();
    Box50<int> b50(50);
    sum += b50.get();
    sum += ns50::f50(50, 1);
    sum += ns50::mx50(50, 1);
    try { if (50 % 100 == 99) throw d50; }
    catch (Der50 x) { sum += x.w; }
    Der51 d51(51);
    sum += d51.get();
    Box51<int> b51(51);
    sum += b51.get();
    sum += ns51::f51(51, 1);
    sum += ns51::mx51(51, 1);
    try { if (51 % 100 == 99) throw d51; }
    catch (Der51 x) { sum += x.w; }
    Der52 d52(52);
    sum += d52.get();
    Box52<int> b52(52);
    sum += b52.get();
    sum += ns52::f52(52, 1);
    sum += ns52::mx52(52, 1);
    try { if (52 % 100 == 99) throw d52; }
    catch (Der52 x) { sum += x.w; }
    Der53 d53(53);
    sum += d53.get();
    Box53<int> b53(53);
    sum += b53.get();
    sum += ns53::f53(53, 1);
    sum += ns53::mx53(53, 1);
    try { if (53 % 100 == 99) throw d53; }
    catch (Der53 x) { sum += x.w; }
    Der54 d54(54);
    sum += d54.get();
    Box54<int> b54(54);
    sum += b54.get();
    sum += ns54::f54(54, 1);
    sum += ns54::mx54(54, 1);
    try { if (54 % 100 == 99) throw d54; }
    catch (Der54 x) { sum += x.w; }
    Der55 d55(55);
    sum += d55.get();
    Box55<int> b55(55);
    sum += b55.get();
    sum += ns55::f55(55, 1);
    sum += ns55::mx55(55, 1);
    try { if (55 % 100 == 99) throw d55; }
    catch (Der55 x) { sum += x.w; }
    Der56 d56(56);
    sum += d56.get();
    Box56<int> b56(56);
    sum += b56.get();
    sum += ns56::f56(56, 1);
    sum += ns56::mx56(56, 1);
    try { if (56 % 100 == 99) throw d56; }
    catch (Der56 x) { sum += x.w; }
    Der57 d57(57);
    sum += d57.get();
    Box57<int> b57(57);
    sum += b57.get();
    sum += ns57::f57(57, 1);
    sum += ns57::mx57(57, 1);
    try { if (57 % 100 == 99) throw d57; }
    catch (Der57 x) { sum += x.w; }
    Der58 d58(58);
    sum += d58.get();
    Box58<int> b58(58);
    sum += b58.get();
    sum += ns58::f58(58, 1);
    sum += ns58::mx58(58, 1);
    try { if (58 % 100 == 99) throw d58; }
    catch (Der58 x) { sum += x.w; }
    Der59 d59(59);
    sum += d59.get();
    Box59<int> b59(59);
    sum += b59.get();
    sum += ns59::f59(59, 1);
    sum += ns59::mx59(59, 1);
    try { if (59 % 100 == 99) throw d59; }
    catch (Der59 x) { sum += x.w; }
    Der60 d60(60);
    sum += d60.get();
    Box60<int> b60(60);
    sum += b60.get();
    sum += ns60::f60(60, 1);
    sum += ns60::mx60(60, 1);
    try { if (60 % 100 == 99) throw d60; }
    catch (Der60 x) { sum += x.w; }
    Der61 d61(61);
    sum += d61.get();
    Box61<int> b61(61);
    sum += b61.get();
    sum += ns61::f61(61, 1);
    sum += ns61::mx61(61, 1);
    try { if (61 % 100 == 99) throw d61; }
    catch (Der61 x) { sum += x.w; }
    Der62 d62(62);
    sum += d62.get();
    Box62<int> b62(62);
    sum += b62.get();
    sum += ns62::f62(62, 1);
    sum += ns62::mx62(62, 1);
    try { if (62 % 100 == 99) throw d62; }
    catch (Der62 x) { sum += x.w; }
    Der63 d63(63);
    sum += d63.get();
    Box63<int> b63(63);
    sum += b63.get();
    sum += ns63::f63(63, 1);
    sum += ns63::mx63(63, 1);
    try { if (63 % 100 == 99) throw d63; }
    catch (Der63 x) { sum += x.w; }
    Der64 d64(64);
    sum += d64.get();
    Box64<int> b64(64);
    sum += b64.get();
    sum += ns64::f64(64, 1);
    sum += ns64::mx64(64, 1);
    try { if (64 % 100 == 99) throw d64; }
    catch (Der64 x) { sum += x.w; }
    Der65 d65(65);
    sum += d65.get();
    Box65<int> b65(65);
    sum += b65.get();
    sum += ns65::f65(65, 1);
    sum += ns65::mx65(65, 1);
    try { if (65 % 100 == 99) throw d65; }
    catch (Der65 x) { sum += x.w; }
    Der66 d66(66);
    sum += d66.get();
    Box66<int> b66(66);
    sum += b66.get();
    sum += ns66::f66(66, 1);
    sum += ns66::mx66(66, 1);
    try { if (66 % 100 == 99) throw d66; }
    catch (Der66 x) { sum += x.w; }
    Der67 d67(67);
    sum += d67.get();
    Box67<int> b67(67);
    sum += b67.get();
    sum += ns67::f67(67, 1);
    sum += ns67::mx67(67, 1);
    try { if (67 % 100 == 99) throw d67; }
    catch (Der67 x) { sum += x.w; }
    Der68 d68(68);
    sum += d68.get();
    Box68<int> b68(68);
    sum += b68.get();
    sum += ns68::f68(68, 1);
    sum += ns68::mx68(68, 1);
    try { if (68 % 100 == 99) throw d68; }
    catch (Der68 x) { sum += x.w; }
    Der69 d69(69);
    sum += d69.get();
    Box69<int> b69(69);
    sum += b69.get();
    sum += ns69::f69(69, 1);
    sum += ns69::mx69(69, 1);
    try { if (69 % 100 == 99) throw d69; }
    catch (Der69 x) { sum += x.w; }
    Der70 d70(70);
    sum += d70.get();
    Box70<int> b70(70);
    sum += b70.get();
    sum += ns70::f70(70, 1);
    sum += ns70::mx70(70, 1);
    try { if (70 % 100 == 99) throw d70; }
    catch (Der70 x) { sum += x.w; }
    Der71 d71(71);
    sum += d71.get();
    Box71<int> b71(71);
    sum += b71.get();
    sum += ns71::f71(71, 1);
    sum += ns71::mx71(71, 1);
    try { if (71 % 100 == 99) throw d71; }
    catch (Der71 x) { sum += x.w; }
    Der72 d72(72);
    sum += d72.get();
    Box72<int> b72(72);
    sum += b72.get();
    sum += ns72::f72(72, 1);
    sum += ns72::mx72(72, 1);
    try { if (72 % 100 == 99) throw d72; }
    catch (Der72 x) { sum += x.w; }
    Der73 d73(73);
    sum += d73.get();
    Box73<int> b73(73);
    sum += b73.get();
    sum += ns73::f73(73, 1);
    sum += ns73::mx73(73, 1);
    try { if (73 % 100 == 99) throw d73; }
    catch (Der73 x) { sum += x.w; }
    Der74 d74(74);
    sum += d74.get();
    Box74<int> b74(74);
    sum += b74.get();
    sum += ns74::f74(74, 1);
    sum += ns74::mx74(74, 1);
    try { if (74 % 100 == 99) throw d74; }
    catch (Der74 x) { sum += x.w; }
    Der75 d75(75);
    sum += d75.get();
    Box75<int> b75(75);
    sum += b75.get();
    sum += ns75::f75(75, 1);
    sum += ns75::mx75(75, 1);
    try { if (75 % 100 == 99) throw d75; }
    catch (Der75 x) { sum += x.w; }
    Der76 d76(76);
    sum += d76.get();
    Box76<int> b76(76);
    sum += b76.get();
    sum += ns76::f76(76, 1);
    sum += ns76::mx76(76, 1);
    try { if (76 % 100 == 99) throw d76; }
    catch (Der76 x) { sum += x.w; }
    Der77 d77(77);
    sum += d77.get();
    Box77<int> b77(77);
    sum += b77.get();
    sum += ns77::f77(77, 1);
    sum += ns77::mx77(77, 1);
    try { if (77 % 100 == 99) throw d77; }
    catch (Der77 x) { sum += x.w; }
    Der78 d78(78);
    sum += d78.get();
    Box78<int> b78(78);
    sum += b78.get();
    sum += ns78::f78(78, 1);
    sum += ns78::mx78(78, 1);
    try { if (78 % 100 == 99) throw d78; }
    catch (Der78 x) { sum += x.w; }
    Der79 d79(79);
    sum += d79.get();
    Box79<int> b79(79);
    sum += b79.get();
    sum += ns79::f79(79, 1);
    sum += ns79::mx79(79, 1);
    try { if (79 % 100 == 99) throw d79; }
    catch (Der79 x) { sum += x.w; }
    Der80 d80(80);
    sum += d80.get();
    Box80<int> b80(80);
    sum += b80.get();
    sum += ns80::f80(80, 1);
    sum += ns80::mx80(80, 1);
    try { if (80 % 100 == 99) throw d80; }
    catch (Der80 x) { sum += x.w; }
    Der81 d81(81);
    sum += d81.get();
    Box81<int> b81(81);
    sum += b81.get();
    sum += ns81::f81(81, 1);
    sum += ns81::mx81(81, 1);
    try { if (81 % 100 == 99) throw d81; }
    catch (Der81 x) { sum += x.w; }
    Der82 d82(82);
    sum += d82.get();
    Box82<int> b82(82);
    sum += b82.get();
    sum += ns82::f82(82, 1);
    sum += ns82::mx82(82, 1);
    try { if (82 % 100 == 99) throw d82; }
    catch (Der82 x) { sum += x.w; }
    Der83 d83(83);
    sum += d83.get();
    Box83<int> b83(83);
    sum += b83.get();
    sum += ns83::f83(83, 1);
    sum += ns83::mx83(83, 1);
    try { if (83 % 100 == 99) throw d83; }
    catch (Der83 x) { sum += x.w; }
    Der84 d84(84);
    sum += d84.get();
    Box84<int> b84(84);
    sum += b84.get();
    sum += ns84::f84(84, 1);
    sum += ns84::mx84(84, 1);
    try { if (84 % 100 == 99) throw d84; }
    catch (Der84 x) { sum += x.w; }
    Der85 d85(85);
    sum += d85.get();
    Box85<int> b85(85);
    sum += b85.get();
    sum += ns85::f85(85, 1);
    sum += ns85::mx85(85, 1);
    try { if (85 % 100 == 99) throw d85; }
    catch (Der85 x) { sum += x.w; }
    Der86 d86(86);
    sum += d86.get();
    Box86<int> b86(86);
    sum += b86.get();
    sum += ns86::f86(86, 1);
    sum += ns86::mx86(86, 1);
    try { if (86 % 100 == 99) throw d86; }
    catch (Der86 x) { sum += x.w; }
    Der87 d87(87);
    sum += d87.get();
    Box87<int> b87(87);
    sum += b87.get();
    sum += ns87::f87(87, 1);
    sum += ns87::mx87(87, 1);
    try { if (87 % 100 == 99) throw d87; }
    catch (Der87 x) { sum += x.w; }
    Der88 d88(88);
    sum += d88.get();
    Box88<int> b88(88);
    sum += b88.get();
    sum += ns88::f88(88, 1);
    sum += ns88::mx88(88, 1);
    try { if (88 % 100 == 99) throw d88; }
    catch (Der88 x) { sum += x.w; }
    Der89 d89(89);
    sum += d89.get();
    Box89<int> b89(89);
    sum += b89.get();
    sum += ns89::f89(89, 1);
    sum += ns89::mx89(89, 1);
    try { if (89 % 100 == 99) throw d89; }
    catch (Der89 x) { sum += x.w; }
    Der90 d90(90);
    sum += d90.get();
    Box90<int> b90(90);
    sum += b90.get();
    sum += ns90::f90(90, 1);
    sum += ns90::mx90(90, 1);
    try { if (90 % 100 == 99) throw d90; }
    catch (Der90 x) { sum += x.w; }
    Der91 d91(91);
    sum += d91.get();
    Box91<int> b91(91);
    sum += b91.get();
    sum += ns91::f91(91, 1);
    sum += ns91::mx91(91, 1);
    try { if (91 % 100 == 99) throw d91; }
    catch (Der91 x) { sum += x.w; }
    Der92 d92(92);
    sum += d92.get();
    Box92<int> b92(92);
    sum += b92.get();
    sum += ns92::f92(92, 1);
    sum += ns92::mx92(92, 1);
    try { if (92 % 100 == 99) throw d92; }
    catch (Der92 x) { sum += x.w; }
    Der93 d93(93);
    sum += d93.get();
    Box93<int> b93(93);
    sum += b93.get();
    sum += ns93::f93(93, 1);
    sum += ns93::mx93(93, 1);
    try { if (93 % 100 == 99) throw d93; }
    catch (Der93 x) { sum += x.w; }
    Der94 d94(94);
    sum += d94.get();
    Box94<int> b94(94);
    sum += b94.get();
    sum += ns94::f94(94, 1);
    sum += ns94::mx94(94, 1);
    try { if (94 % 100 == 99) throw d94; }
    catch (Der94 x) { sum += x.w; }
    Der95 d95(95);
    sum += d95.get();
    Box95<int> b95(95);
    sum += b95.get();
    sum += ns95::f95(95, 1);
    sum += ns95::mx95(95, 1);
    try { if (95 % 100 == 99) throw d95; }
    catch (Der95 x) { sum += x.w; }
    Der96 d96(96);
    sum += d96.get();
    Box96<int> b96(96);
    sum += b96.get();
    sum += ns96::f96(96, 1);
    sum += ns96::mx96(96, 1);
    try { if (96 % 100 == 99) throw d96; }
    catch (Der96 x) { sum += x.w; }
    Der97 d97(97);
    sum += d97.get();
    Box97<int> b97(97);
    sum += b97.get();
    sum += ns97::f97(97, 1);
    sum += ns97::mx97(97, 1);
    try { if (97 % 100 == 99) throw d97; }
    catch (Der97 x) { sum += x.w; }
    Der98 d98(98);
    sum += d98.get();
    Box98<int> b98(98);
    sum += b98.get();
    sum += ns98::f98(98, 1);
    sum += ns98::mx98(98, 1);
    try { if (98 % 100 == 99) throw d98; }
    catch (Der98 x) { sum += x.w; }
    Der99 d99(99);
    sum += d99.get();
    Box99<int> b99(99);
    sum += b99.get();
    sum += ns99::f99(99, 1);
    sum += ns99::mx99(99, 1);
    try { if (99 % 100 == 99) throw d99; }
    catch (Der99 x) { sum += x.w; }
    Der100 d100(100);
    sum += d100.get();
    Box100<int> b100(100);
    sum += b100.get();
    sum += ns100::f100(100, 1);
    sum += ns100::mx100(100, 1);
    try { if (100 % 100 == 99) throw d100; }
    catch (Der100 x) { sum += x.w; }
    Der101 d101(101);
    sum += d101.get();
    Box101<int> b101(101);
    sum += b101.get();
    sum += ns101::f101(101, 1);
    sum += ns101::mx101(101, 1);
    try { if (101 % 100 == 99) throw d101; }
    catch (Der101 x) { sum += x.w; }
    Der102 d102(102);
    sum += d102.get();
    Box102<int> b102(102);
    sum += b102.get();
    sum += ns102::f102(102, 1);
    sum += ns102::mx102(102, 1);
    try { if (102 % 100 == 99) throw d102; }
    catch (Der102 x) { sum += x.w; }
    Der103 d103(103);
    sum += d103.get();
    Box103<int> b103(103);
    sum += b103.get();
    sum += ns103::f103(103, 1);
    sum += ns103::mx103(103, 1);
    try { if (103 % 100 == 99) throw d103; }
    catch (Der103 x) { sum += x.w; }
    Der104 d104(104);
    sum += d104.get();
    Box104<int> b104(104);
    sum += b104.get();
    sum += ns104::f104(104, 1);
    sum += ns104::mx104(104, 1);
    try { if (104 % 100 == 99) throw d104; }
    catch (Der104 x) { sum += x.w; }
    Der105 d105(105);
    sum += d105.get();
    Box105<int> b105(105);
    sum += b105.get();
    sum += ns105::f105(105, 1);
    sum += ns105::mx105(105, 1);
    try { if (105 % 100 == 99) throw d105; }
    catch (Der105 x) { sum += x.w; }
    Der106 d106(106);
    sum += d106.get();
    Box106<int> b106(106);
    sum += b106.get();
    sum += ns106::f106(106, 1);
    sum += ns106::mx106(106, 1);
    try { if (106 % 100 == 99) throw d106; }
    catch (Der106 x) { sum += x.w; }
    Der107 d107(107);
    sum += d107.get();
    Box107<int> b107(107);
    sum += b107.get();
    sum += ns107::f107(107, 1);
    sum += ns107::mx107(107, 1);
    try { if (107 % 100 == 99) throw d107; }
    catch (Der107 x) { sum += x.w; }
    Der108 d108(108);
    sum += d108.get();
    Box108<int> b108(108);
    sum += b108.get();
    sum += ns108::f108(108, 1);
    sum += ns108::mx108(108, 1);
    try { if (108 % 100 == 99) throw d108; }
    catch (Der108 x) { sum += x.w; }
    Der109 d109(109);
    sum += d109.get();
    Box109<int> b109(109);
    sum += b109.get();
    sum += ns109::f109(109, 1);
    sum += ns109::mx109(109, 1);
    try { if (109 % 100 == 99) throw d109; }
    catch (Der109 x) { sum += x.w; }
    Der110 d110(110);
    sum += d110.get();
    Box110<int> b110(110);
    sum += b110.get();
    sum += ns110::f110(110, 1);
    sum += ns110::mx110(110, 1);
    try { if (110 % 100 == 99) throw d110; }
    catch (Der110 x) { sum += x.w; }
    Der111 d111(111);
    sum += d111.get();
    Box111<int> b111(111);
    sum += b111.get();
    sum += ns111::f111(111, 1);
    sum += ns111::mx111(111, 1);
    try { if (111 % 100 == 99) throw d111; }
    catch (Der111 x) { sum += x.w; }
    Der112 d112(112);
    sum += d112.get();
    Box112<int> b112(112);
    sum += b112.get();
    sum += ns112::f112(112, 1);
    sum += ns112::mx112(112, 1);
    try { if (112 % 100 == 99) throw d112; }
    catch (Der112 x) { sum += x.w; }
    Der113 d113(113);
    sum += d113.get();
    Box113<int> b113(113);
    sum += b113.get();
    sum += ns113::f113(113, 1);
    sum += ns113::mx113(113, 1);
    try { if (113 % 100 == 99) throw d113; }
    catch (Der113 x) { sum += x.w; }
    Der114 d114(114);
    sum += d114.get();
    Box114<int> b114(114);
    sum += b114.get();
    sum += ns114::f114(114, 1);
    sum += ns114::mx114(114, 1);
    try { if (114 % 100 == 99) throw d114; }
    catch (Der114 x) { sum += x.w; }
    Der115 d115(115);
    sum += d115.get();
    Box115<int> b115(115);
    sum += b115.get();
    sum += ns115::f115(115, 1);
    sum += ns115::mx115(115, 1);
    try { if (115 % 100 == 99) throw d115; }
    catch (Der115 x) { sum += x.w; }
    Der116 d116(116);
    sum += d116.get();
    Box116<int> b116(116);
    sum += b116.get();
    sum += ns116::f116(116, 1);
    sum += ns116::mx116(116, 1);
    try { if (116 % 100 == 99) throw d116; }
    catch (Der116 x) { sum += x.w; }
    Der117 d117(117);
    sum += d117.get();
    Box117<int> b117(117);
    sum += b117.get();
    sum += ns117::f117(117, 1);
    sum += ns117::mx117(117, 1);
    try { if (117 % 100 == 99) throw d117; }
    catch (Der117 x) { sum += x.w; }
    Der118 d118(118);
    sum += d118.get();
    Box118<int> b118(118);
    sum += b118.get();
    sum += ns118::f118(118, 1);
    sum += ns118::mx118(118, 1);
    try { if (118 % 100 == 99) throw d118; }
    catch (Der118 x) { sum += x.w; }
    Der119 d119(119);
    sum += d119.get();
    Box119<int> b119(119);
    sum += b119.get();
    sum += ns119::f119(119, 1);
    sum += ns119::mx119(119, 1);
    try { if (119 % 100 == 99) throw d119; }
    catch (Der119 x) { sum += x.w; }
    printf("sum=%ld\n", sum);
    return 0;
}
