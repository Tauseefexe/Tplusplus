#include "../../tpp_stl.hpp"
int printf(const char *fmt, ...);
int main() {
    std::vector<int> v;
    int i;
    for (i = 0; i < 5; i = i + 1) v.push_back(i * 10);
    printf("size=%d\n", v.size());
    printf("v3=%d\n", v[3]);
    v[3] = 99;
    printf("v3=%d\n", v[3]);
    try {
        printf("at=%d\n", v.at(1));
        v.at(10);
    } catch (std::out_of_range e) {
        printf("caught %s\n", e.what());
    }
    std::pair<int, double> p;
    p.first = 1;
    p.second = 2.5;
    printf("pair %d %g\n", p.first, p.second);
    printf("min=%d max=%d\n", std::min(3, 7), std::max(3, 7));
    {
        int a = 1, b = 2;
        std::swap(a, b);
        printf("swap %d %d\n", a, b);
    }
    std::vector<double> dv;
    dv.push_back(1.5);
    dv.push_back(2.5);
    printf("dv %d %g %g\n", dv.size(), dv[0], dv[1]);
    printf("done\n");
    return 0;
}
