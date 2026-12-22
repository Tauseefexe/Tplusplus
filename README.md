# T++ — The Tiny C++ Compiler

**T++ is T++ — the legendary Tiny C Compiler — grown into a tiny, blazing-fast C++ compiler.**
Small enough to read in an afternoon. Fast enough to compile 3,600 lines of C++ in 13 ms.
A complete "everyday C++" toolchain — classes, templates, exceptions, RTTI, namespaces — in a single small codebase.

> **Based on [TCC](https://bellard.org/tcc/) by Fabrice Bellard** (LGPL v2.1).
> T++ modifications Copyright (c) 2026 **Tauseef Ahmad Umar**.
> Fabrice Bellard's authorship and the LGPL license are fully retained — see `COPYING`, `RELICENSING`, and the `README` file.

---

## Highlights

- ⚡ **Faster than T++ itself on C** (~25 ms for a 12,000-line file) and **~30x faster than g++** on C++
- 🧰 **Full "everyday C++"**: classes, inheritance, virtuals, ctors/dtors, references, overloading, `new`/`delete`, casts
- 🚀 **Tier-2 C++**: namespaces, templates, operator overloading, exceptions, RTTI (`typeid`, `dynamic_cast`)
- 📦 **Mini-STL**: `std::vector`, `std::pair`, `std::out_of_range`, `std::min/max/swap` (`tpp_stl.hpp`)
- 🏃 **`-run` in-memory execution**: `t++ -run hello.cpp` compiles to memory and runs — no binary written
- 🗂 **Persistent compile cache** (ccache-style, built in): warm `-c` rebuilds finish in ~3 ms
- 🪟 **Windows**: cross-build `t++.exe` with `make cross-x86_64-win32`
- ✅ **Battle-tested**: three test batteries (including g++ self-build) must pass after every change

## Quick start

```sh
./configure
make            # builds t++ (the T++ driver) and libtc++1.a
```

```sh
t++ hello.cpp -o hello        # compile and link
t++ -run hello.cpp            # compile to memory and run instantly
t++ -c foo.cpp -o foo.o       # object file (cached on the next build)
```

A taste of what compiles:

```cpp
// demo.cpp — classes, virtuals, namespaces, templates, exceptions, RTTI
#include "tpp_stl.hpp"
int printf(const char *, ...);

namespace math {
    template<class T> T max2(T a, T b) { return a > b ? a : b; }
}

struct Shape {
    virtual int area() = 0;
    virtual ~Shape() {}
};
struct Rect : Shape {
    int w, h;
    Rect(int w, int h) : w(w), h(h) {}
    int area() { return w * h; }
};

int main() {
    try {
        std::vector<int> v;
        v.push_back(3); v.push_back(7);
        Rect r(3, 4);
        Shape *s = &r;
        printf("%d %d %g\n", math::max2(2, 5), s->area(),
               std::min(1.5, 2.5));
    } catch (std::out_of_range e) {
        printf("caught %s\n", e.what());
    }
    return 0;
}
```

## C++ support (v1.0.0)

**Everyday C++ (Tier 1):**
- Classes/structs: ctors (overloads, default args), dtors, automatic destruction, `new`/`delete`
- Single inheritance, virtual methods, vtables, dynamic dispatch, base-first ctor chains
- `public`/`protected`/`private`, static members, member initializer lists, const methods
- References, `bool`, function/method/ctor overloading (`long` vs `long long` distinct)
- `static_cast` / `reinterpret_cast` / `const_cast` / `dynamic_cast` (single inheritance, pointers)
- Out-of-class definitions: `S::S(){}`, `S::~S(){}`, `int S::f(){}`, `int S::n = 5;`

**Tier 2:**
- **Namespaces**: nested, anonymous, aliases, `using`, `N::x` everywhere
- **Templates**: function + class templates, argument deduction, qualified/unqualified instantiation
- **Operator overloading**: `+ - * / == != < > <= >= << >> = () [] ++ -- ->`, member and non-member
- **Exceptions**: `try`/`catch (T)`/`catch (T&)`/`catch (...)`, `throw`, rethrow, nested try
- **RTTI**: `typeid(x)` with `.name()` and `==`, checked `dynamic_cast<T*>`
- **Mini-STL**: `std::vector`, `std::pair`, `std::out_of_range`, `std::min/max/swap`

**Known subset gaps** (documented honestly):
- No template specialization, non-type parameters, or default template args; fn templates may not return class types
- No stack-unwind destructors during exception propagation; `throw;` only from catch bodies
- `typeid` cross-TU equality falls back to name comparison; `dynamic_cast` is single-inheritance/pointer-only
- Vector element destructors don't run; no iterators/algorithms in the mini-STL
- Plain local classes with in-class methods are unsupported (define methods out of class)

## Speed

Measured on x86-64 Linux (same machine, same input):

| Workload | T++ | T++ 0.9.27 | g++ / g++ |
|---|---|---|---|
| `t++gen.c` — 12,000 lines of C | **23–26 ms** | 25–28 ms | 420 ms |
| `big.cpp` — 3,600 lines of C++ (classes, templates, exceptions) | **13 ms** | — | 414 ms |
| warm `-c` rebuild (object cache) | **~3 ms** | — | — |

Built with `-Ofast -march=native -flto`. For a portable binary use
`make CFLAGS="-Wall -O3 -flto ..."`. Note: running T++ from a network
filesystem makes every `#include` probe cost a network round-trip — keep
the compiler on a local disk.

## Testing

```sh
make -C tests test        # T++ test suite + g++ self-build (memtest)
cd tests/cppneg && sh run.sh   # 32 negative C++ checks
cd tests/cpp2   && sh run.sh   # Tier-2 feature battery (12 tests)
./t++ demo.cpp -o demo && ./demo   # byte-exact reference output
```

## Windows

**One-click build: double-click `build.bat`.** It finds the first
available compiler on your PATH and builds `t++.exe` with the highest
optimization that cannot change program results (no `-Ofast`/
`-ffast-math`; `-fno-strict-aliasing` is kept — the source needs it):

| Priority | Compiler | Flags |
|---|---|---|
| 1 | **g++** (MSYS2/MinGW) | `-O3 -march=native -fno-strict-aliasing -static-libgcc -s` + `-flto` (auto-fallback) |
| 2 | **clang** | `-O3 -march=native -fno-strict-aliasing -s` + `-flto` (auto-fallback) |
| 3 | **MSVC** (`cl`, Developer Prompt) | `/O2 /GL` + link `/LTCG /opt:ref,icf` |
| 4 | **t++** (any T++/T++ on PATH) | stock (t++ has no opt-level tradeoff) |
| 5 | manual | `build.bat -c "your-compiler your-flags"` |

Extra options: `build.bat -nolto` (skip LTO attempt), `build.bat -clean`.
The underlying builder is `win32\build-t++.bat` (g++, MSVC `cl`, or t++).

**Cross build from Linux:** `make cross-x86_64-win32` → `x86_64-win32-t++.exe`.

## License & credits

- T++ and T++ are licensed under the **GNU Lesser General Public License v2.1** — see `COPYING`.
- TCC is Copyright (c) 2001-2004 **Fabrice Bellard** and contributors.
- T++ modifications are Copyright (c) 2026 **Tauseef Ahmad Umar**.
- `RELICENSING` documents the licensing history — nothing was taken away from the original authors.

## Contact

- **Tauseef Ahmad Umar** — dr.tauseefumar@gmail.com
- GitHub: [Tauseefexe](https://github.com/Tauseefexe)
