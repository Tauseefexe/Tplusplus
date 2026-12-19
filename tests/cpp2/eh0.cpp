int printf(const char *fmt, ...);
int main() {
    try { throw 7; } catch (int e) { printf("got %d\n", e); }
    return 0;
}
