/* tpp_stl.hpp -- T++ mini-STL (pragmatic everyday-C++ subset)
 * Part of T++ 1.0.0 -- Copyright (c) 2026 Tauseef Ahmad Umar
 * T++ modifications; original TCC by Fabrice Bellard.
 *
 * Subset: vector, pair, out_of_range, min, max, swap.
 * Known gaps (T++ v1): element destructors do not run when a vector is
 * destroyed or cleared; no iterators; no specialization; at() throws
 * std::out_of_range.
 */
#ifndef TPP_STL_HPP
#define TPP_STL_HPP

extern "C" {
    void *malloc(unsigned long);
    void free(void *);
}

namespace std {

    struct out_of_range {
        const char *msg;
        out_of_range() { msg = "out_of_range"; }
        out_of_range(const char *m) { msg = m; }
        const char *what() { return msg; }
    };

    template<class T> class vector {
        T *data_;
        int size_;
        int cap_;
    public:
        vector() { data_ = 0; size_ = 0; cap_ = 0; }
        ~vector() { if (data_) free(data_); }
        int size() { return size_; }
        bool empty() { return size_ == 0; }
        void clear() { size_ = 0; }
        void reserve(int n) {
            T *nd;
            int i;
            if (n <= cap_) return;
            nd = (T*)malloc(n * sizeof(T));
            for (i = 0; i < size_; i = i + 1) nd[i] = data_[i];
            if (data_) free(data_);
            data_ = nd;
            cap_ = n;
        }
        void push_back(const T &v) {
            if (size_ == cap_) reserve(cap_ ? cap_ * 2 : 4);
            data_[size_] = v;
            size_ = size_ + 1;
        }
        T &operator[](int i) { return data_[i]; }
        T &at(int i) {
            if (i < 0 || i >= size_) throw out_of_range("vector::at");
            return data_[i];
        }
    };

    template<class K, class V> struct pair {
        K first;
        V second;
    };

    template<class T> T min(T a, T b) { return a < b ? a : b; }
    template<class T> T max(T a, T b) { return a > b ? a : b; }
    template<class T> void swap(T &a, T &b) {
        T t;
        t = a; a = b; b = t;
    }
}

#endif
