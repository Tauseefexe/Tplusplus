/*
 *  T++ - Tiny C++ Compiler
 * 
 *  Copyright (c) 2001-2004 Fabrice Bellard
 *  T++ modifications Copyright (c) 2026 Tauseef Ahmad Umar
 *
 * This library is free software; you can redistribute it and/or
 * modify it under the terms of the GNU Lesser General Public
 * License as published by the Free Software Foundation; either
 * version 2 of the License, or (at your option) any later version.
 *
 * This library is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
 * Lesser General Public License for more details.
 *
 * You should have received a copy of the GNU Lesser General Public
 * License along with this library; if not, write to the Free Software
 * Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA  02111-1307  USA
 */

#include "t++.h"
#if ONE_SOURCE
# include "libtc++.c"
#endif
#include "t++tools.c"

static const char help[] =
    "T++ " TPP_VERSION" - The Tiny C++ Compiler, by Tauseef Ahmad Umar\n"
    "Based on TCC - Copyright (C) 2001-2006 Fabrice Bellard\n *  T++ modifications Copyright (C) 2026 Tauseef Ahmad Umar\n"
    "Usage: t++ [options...] [-o outfile] [-c] infile(s)...\n"
    "       t++ [options...] -run infile [arguments...]\n"
    "General options:\n"
    "  -c          compile only - generate an object file\n"
    "  -o outfile  set output filename\n"
    "  -run        run compiled source\n"
    "  -fflag      set or reset (with 'no-' prefix) 'flag' (see t++ -hh)\n"
    "  -Wwarning   set or reset (with 'no-' prefix) 'warning' (see t++ -hh)\n"
    "  -w          disable all warnings\n"
    "  -v -vv      show version, show search paths or loaded files\n"
    "  -h -hh      show this, show more help\n"
    "  -bench      show compilation statistics\n"
    "  -           use stdin pipe as infile\n"
    "  @listfile   read arguments from listfile\n"
    "Preprocessor options:\n"
    "  -Idir       add include path 'dir'\n"
    "  -Dsym[=val] define 'sym' with value 'val'\n"
    "  -Usym       undefine 'sym'\n"
    "  -E          preprocess only\n"
    "Linker options:\n"
    "  -Ldir       add library path 'dir'\n"
    "  -llib       link with dynamic or static library 'lib'\n"
    "  -r          generate (relocatable) object file\n"
    "  -shared     generate a shared library/dll\n"
    "  -rdynamic   export all global symbols to dynamic linker\n"
    "  -soname     set name for shared library to be used at runtime\n"
    "  -Wl,-opt[=val]  set linker option (see t++ -hh)\n"
    "Debugger options:\n"
    "  -g          generate runtime debug info\n"
#ifdef CONFIG_TPP_BCHECK
    "  -b          compile with built-in memory and bounds checker (implies -g)\n"
#endif
#ifdef CONFIG_TPP_BACKTRACE
    "  -bt N       show N callers in stack traces\n"
#endif
    "Misc. options:\n"
    "  -x[c|a|n]   specify type of the next infile\n"
    "  -nostdinc   do not use standard system include paths\n"
    "  -nostdlib   do not link with standard crt and libraries\n"
    "  -Bdir       set t++s private include/library dir\n"
    "  -MD         generate dependency file for make\n"
    "  -MF file    specify dependency file name\n"
    "  -m32/64     defer to i386/x86_64 cross compiler\n"
    "Tools:\n"
    "  create library  : t++ -ar [rcsv] lib.a files\n"
#ifdef TPP_TARGET_PE
    "  create def file : t++ -impdef lib.dll [-v] [-o lib.def]\n"
#endif
    ;

static const char help2[] =
    "T++ " TPP_VERSION" - The Tiny C++ Compiler - More Options\n"
    "Special options:\n"
    "  -P -P1                        with -E: no/alternative #line output\n"
    "  -dD -dM                       with -E: output #define directives\n"
    "  -pthread                      same as -D_REENTRANT and -lpthread\n"
    "  -On                           same as -D__OPTIMIZE__ for n > 0\n"
    "  -Wp,-opt                      same as -opt\n"
    "  -include file                 include 'file' above each input file\n"
    "  -isystem dir                  add 'dir' to system include path\n"
    "  -static                       link to static libraries (not recommended)\n"
    "  -dumpversion                  print version\n"
    "  -print-search-dirs            print search paths\n"
    "  -dt                           with -run/-E: auto-define 'test_...' macros\n"
    "Ignored options:\n"
    "  --param  -pedantic  -pipe  -s  -std  -traditional\n"
    "-W... warnings:\n"
    "  all                           turn on some (*) warnings\n"
    "  error                         stop after first warning\n"
    "  unsupported                   warn about ignored options, pragmas, etc.\n"
    "  write-strings                 strings are const\n"
    "  implicit-function-declaration warn for missing prototype (*)\n"
    "-f[no-]... flags:\n"
    "  unsigned-char                 default char is unsigned\n"
    "  signed-char                   default char is signed\n"
    "  common                        use common section instead of bss\n"
    "  leading-underscore            decorate extern symbols\n"
    "  ms-extensions                 allow anonymous struct in struct\n"
    "  dollars-in-identifiers        allow '$' in C symbols\n"
    "-m... target specific options:\n"
    "  ms-bitfields                  use MSVC bitfield layout\n"
#ifdef TPP_TARGET_ARM
    "  float-abi                     hard/softfp on arm\n"
#endif
#ifdef TPP_TARGET_X86_64
    "  no-sse                        disable floats on x86_64\n"
#endif
    "-Wl,... linker options:\n"
    "  -nostdlib                     do not link with standard crt/libs\n"
    "  -[no-]whole-archive           load lib(s) fully/only as needed\n"
    "  -export-all-symbols           same as -rdynamic\n"
    "  -image-base= -Ttext=          set base address of executable\n"
    "  -section-alignment=           set section alignment in executable\n"
#ifdef TPP_TARGET_PE
    "  -file-alignment=              set PE file alignment\n"
    "  -stack=                       set PE stack reserve\n"
    "  -large-address-aware          set related PE option\n"
    "  -subsystem=[console/windows]  set PE subsystem\n"
    "  -oformat=[pe-* binary]        set executable output format\n"
    "Predefined macros:\n"
    "  t++ -E -dM - < nul\n"
#else
    "  -rpath=                       set dynamic library search path\n"
    "  -enable-new-dtags             set DT_RUNPATH instead of DT_RPATH\n"
    "  -soname=                      set DT_SONAME elf tag\n"
    "  -Bsymbolic                    set DT_SYMBOLIC elf tag\n"
    "  -oformat=[elf32/64-* binary]  set executable output format\n"
    "  -init= -fini= -as-needed -O   (ignored)\n"
    "Predefined macros:\n"
    "  t++ -E -dM - < /dev/null\n"
#endif
    "See also the manual for more details.\n"
    ;

static const char version[] =
    "T++ version " TPP_VERSION" ("
#ifdef TPP_TARGET_I386
        "i386"
#elif defined TPP_TARGET_X86_64
        "x86_64"
#elif defined TPP_TARGET_C67
        "C67"
#elif defined TPP_TARGET_ARM
        "ARM"
#elif defined TPP_TARGET_ARM64
        "AArch64"
#endif
#ifdef TPP_ARM_HARDFLOAT
        " Hard Float"
#endif
#ifdef TPP_TARGET_PE
        " Windows"
#elif defined(TPP_TARGET_MACHO)
        " Darwin"
#elif defined(__FreeBSD__) || defined(__FreeBSD_kernel__)
        " FreeBSD"
#else
        " Linux"
#endif
    ")\n"
    ;

static void print_dirs(const char *msg, char **paths, int nb_paths)
{
    int i;
    printf("%s:\n%s", msg, nb_paths ? "" : "  -\n");
    for(i = 0; i < nb_paths; i++)
        printf("  %s\n", paths[i]);
}

static void print_search_dirs(TPPState *s)
{
    printf("install: %s\n", s->tpp_lib_path);
    /* print_dirs("programs", NULL, 0); */
    print_dirs("include", s->sysinclude_paths, s->nb_sysinclude_paths);
    print_dirs("libraries", s->library_paths, s->nb_library_paths);
    printf("libtc++1:\n  %s/" TPP_LIBTCPP1 "\n", s->tpp_lib_path);
#ifndef TPP_TARGET_PE
    print_dirs("crt", s->crt_paths, s->nb_crt_paths);
    printf("elfinterp:\n  %s\n",  DEFAULT_ELFINTERP(s));
#endif
}

static void set_environment(TPPState *s)
{
    char * path;

    path = getenv("C_INCLUDE_PATH");
    if(path != NULL) {
        tpp_add_sysinclude_path(s, path);
    }
    path = getenv("CPATH");
    if(path != NULL) {
        tpp_add_include_path(s, path);
    }
    path = getenv("LIBRARY_PATH");
    if(path != NULL) {
        tpp_add_library_path(s, path);
    }
}

static char *default_outputfile(TPPState *s, const char *first_file)
{
    char buf[1024];
    char *ext;
    const char *name = "a";

    if (first_file && strcmp(first_file, "-"))
        name = tpp_basename(first_file);
    snprintf(buf, sizeof(buf), "%s", name);
    ext = tpp_fileextension(buf);
#ifdef TPP_TARGET_PE
    if (s->output_type == TPP_OUTPUT_DLL)
        strcpy(ext, ".dll");
    else
    if (s->output_type == TPP_OUTPUT_EXE)
        strcpy(ext, ".exe");
    else
#endif
    if (s->output_type == TPP_OUTPUT_OBJ && !s->option_r && *ext)
        strcpy(ext, ".o");
    else
        strcpy(buf, "a.out");
    return tpp_strdup(buf);
}

/* ------------------------------------------------------------------ */
/* T++: persistent object-file cache (ccache-style).  Stock T++ has no
   compile cache; T++ hashes the source and the driver arguments and on
   a hit copies the cached object instead of recompiling.  Disable with
   TPP_CACHE=0; override the location with TPP_CACHE=<dir>. */
#if defined(_WIN32)
#include <direct.h>
#define tpp_mkdir(p) _mkdir(p)
#else
#include <sys/stat.h>
#include <sys/types.h>
#define tpp_mkdir(p) mkdir(p, 0777)
#endif

static unsigned long long tpp_fvnh(unsigned long long h, const void *data, int len)
{
    const unsigned char *p = (const unsigned char *)data;
    int i;
    for (i = 0; i < len; ++i) {
        h ^= (unsigned long long)p[i];
        h *= 0x100000001b3ULL;
    }
    return h;
}

static int tpp_cache_dir(char *buf, int size)
{
    const char *e = getenv("TPP_CACHE");
    const char *home;
    buf[0] = 0;
    if (e && (!strcmp(e, "0") || !strcmp(e, "off")))
        return 0;
    if (e && *e) {
        snprintf(buf, size, "%s", e);
        return 1;
    }
#if defined(_WIN32)
    home = getenv("LOCALAPPDATA");
    if (!home)
        return 0;
    snprintf(buf, size, "%s/tpp-cache", home);
#else
    home = getenv("XDG_CACHE_HOME");
    if (home && *home) {
        snprintf(buf, size, "%s/tpp", home);
    } else {
        home = getenv("HOME");
        if (!home)
            return 0;
        snprintf(buf, size, "%s/.cache/tpp", home);
    }
#endif
    return 1;
}

static void tpp_mkdir_p(const char *dir)
{
    char tmp[512];
    char *p;
    snprintf(tmp, sizeof tmp, "%s", dir);
    for (p = tmp + 1; *p; ++p) {
        if (*p == '/') {
            *p = 0;
            tpp_mkdir(tmp);
            *p = '/';
        }
    }
    tpp_mkdir(tmp);
}

static unsigned long long tpp_cache_key(const char *srcfile, int argc, char **argv)
{
    unsigned long long h = 0xcbf29ce484222325ULL;
    FILE *f;
    char buf[16384];
    int i, len;
    /* compiler identity + every argument (not argv[0]: it is the path of
       the t++ binary itself and may legitimately differ across runs) */
    h = tpp_fvnh(h, "TPPOBJ1", 8);
    for (i = 1; i < argc; ++i)
        h = tpp_fvnh(h, argv[i], (int)strlen(argv[i]) + 1);
    f = fopen(srcfile, "rb");
    if (!f)
        return 0;
    while ((len = (int)fread(buf, 1, sizeof buf, f)) > 0)
        h = tpp_fvnh(h, buf, len);
    fclose(f);
    return h ? h : 1;
}

static int tpp_cache_copy(const char *from, const char *to)
{
    FILE *fi, *fo;
    char buf[16384];
    int len;
    fi = fopen(from, "rb");
    if (!fi)
        return -1;
    fo = fopen(to, "wb");
    if (!fo) {
        fclose(fi);
        return -1;
    }
    while ((len = (int)fread(buf, 1, sizeof buf, fi)) > 0) {
        if ((int)fwrite(buf, 1, len, fo) != len) {
            fclose(fi);
            fclose(fo);
            return -1;
        }
    }
    fclose(fi);
    fclose(fo);
    return 0;
}

/* return 1 on cache hit (outfile written) */
static int tpp_cache_lookup(const char *dir, unsigned long long key,
                            const char *outfile)
{
    char path[512];
    snprintf(path, sizeof path, "%s/%016llx.o", dir, key);
    return tpp_cache_copy(path, outfile) == 0;
}

static void tpp_cache_store(const char *dir, unsigned long long key,
                            const char *outfile)
{
    char path[512], tmp[512];
    tpp_mkdir_p(dir);
    snprintf(path, sizeof path, "%s/%016llx.o", dir, key);
    snprintf(tmp, sizeof tmp, "%s/%016llx.tmp", dir, key);
    if (tpp_cache_copy(outfile, tmp) == 0) {
        remove(path); /* Windows rename() will not replace */
        rename(tmp, path);
    }
}

static unsigned getclock_ms(void)
{
#ifdef _WIN32
    return GetTickCount();
#else
    struct timeval tv;
    gettimeofday(&tv, NULL);
    return tv.tv_sec*1000 + (tv.tv_usec+500)/1000;
#endif
}

int main(int argc0, char **argv0)
{
    TPPState *s;
    int ret, opt, n = 0, t = 0;
    unsigned start_time = 0;
    unsigned long long cache_key = 0;
    char cache_dir[512];
    const char *first_file;
    int argc; char **argv;
    FILE *ppfp = stdout;

redo:
    argc = argc0, argv = argv0;
    s = tpp_new();
    /* T++: when run from the build tree, use the directory of the
       executable as private lib dir if it contains libtc++1.a */
    {
        const char *p, *slash = NULL;
        char tpp_dir[1024];
        int tpp_len;
        for (p = argv0[0]; *p; ++p)
            if (*p == '/' || *p == '\\')
                slash = p;
        tpp_len = slash ? (int)(slash - argv0[0]) : 0;
        if (tpp_len > 0 && tpp_len < (int)sizeof(tpp_dir) - 32) {
            FILE *f;
            memcpy(tpp_dir, argv0[0], tpp_len);
            strcpy(tpp_dir + tpp_len, "/include/stddef.h");
            f = fopen(tpp_dir, "r");
            if (f) {
                fclose(f);
                tpp_dir[tpp_len] = 0;
                tpp_set_lib_path(s, tpp_dir);
                /* also expose our own include/ dir (stddef.h, stdarg.h ...) */
                strcpy(tpp_dir + tpp_len, "/include");
                tpp_add_sysinclude_path(s, tpp_dir);
                tpp_dir[tpp_len] = 0;
            }
        }
    }
    opt = tpp_parse_args(s, &argc, &argv, 1);

    if ((n | t) == 0) {
        if (opt == OPT_HELP)
            return printf(help), 1;
        if (opt == OPT_HELP2)
            return printf(help2), 1;
        if (opt == OPT_M32 || opt == OPT_M64)
            tpp_tool_cross(s, argv, opt); /* never returns */
        if (s->verbose)
            printf(version);
        if (opt == OPT_AR)
            return tpp_tool_ar(s, argc, argv);
#ifdef TPP_TARGET_PE
        if (opt == OPT_IMPDEF)
            return tpp_tool_impdef(s, argc, argv);
#endif
        if (opt == OPT_V)
            return 0;
        if (opt == OPT_PRINT_DIRS) {
            /* initialize search dirs */
            set_environment(s);
            tpp_set_output_type(s, TPP_OUTPUT_MEMORY);
            print_search_dirs(s);
            return 0;
        }

        n = s->nb_files;
        if (n == 0)
            tpp_error("no input files\n");

        if (s->output_type == TPP_OUTPUT_PREPROCESS) {
            if (s->outfile) {
                ppfp = fopen(s->outfile, "w");
                if (!ppfp)
                    tpp_error("could not write '%s'", s->outfile);
            }
        } else if (s->output_type == TPP_OUTPUT_OBJ && !s->option_r) {
            if (s->nb_libraries)
                tpp_error("cannot specify libraries with -c");
            if (n > 1 && s->outfile)
                tpp_error("cannot specify output file with -c many files");
            /* T++ object cache: single C/C++ source -> .o */
            if (n == 1 && !s->gen_deps
                && tpp_cache_dir(cache_dir, sizeof cache_dir)) {
                const char *srcf = s->files[s->nb_files - 1]->name;
                const char *ext = strrchr(srcf, '.');
                int is_src;
                if (ext)
                    ext++;
                is_src = ext && ext[0] && (!PATHCMP(ext, "c") || !PATHCMP(ext, "i")
                    || !PATHCMP(ext, "cpp") || !PATHCMP(ext, "cc")
                    || !PATHCMP(ext, "cxx") || !PATHCMP(ext, "c++")
                    || !strcmp(ext, "C"));
                cache_key = is_src ? tpp_cache_key(srcf, argc0, argv0) : 0;
                if (cache_key && tpp_cache_lookup(cache_dir, cache_key,
                        s->outfile ? s->outfile
                                   : default_outputfile(s, srcf))) {
                    tpp_delete(s);
                    return 0;
                }
            }
        } else {
            if (s->option_pthread)
                tpp_set_options(s, "-lpthread");
        }

        if (s->do_bench)
            start_time = getclock_ms();
    }

    set_environment(s);
    if (s->output_type == 0)
        s->output_type = TPP_OUTPUT_EXE;
    tpp_set_output_type(s, s->output_type);
    s->ppfp = ppfp;

    if ((s->output_type == TPP_OUTPUT_MEMORY
      || s->output_type == TPP_OUTPUT_PREPROCESS) && (s->dflag & 16))
        s->dflag |= t ? 32 : 0, s->run_test = ++t, n = s->nb_files;

    /* compile or add each files or library */
    for (first_file = NULL, ret = 0;;) {
        struct filespec *f = s->files[s->nb_files - n];
        s->filetype = f->type;
        s->alacarte_link = f->alacarte;
        if (f->type == AFF_TYPE_LIB) {
            if (tpp_add_library_err(s, f->name) < 0)
                ret = 1;
        } else {
            if (1 == s->verbose)
                printf("-> %s\n", f->name);
            if (!first_file)
                first_file = f->name;
            if (tpp_add_file(s, f->name) < 0)
                ret = 1;
        }
        s->filetype = 0;
        s->alacarte_link = 1;
        if (--n == 0 || ret
            || (s->output_type == TPP_OUTPUT_OBJ && !s->option_r))
            break;
    }

    if (s->run_test) {
        t = 0;
    } else if (s->output_type == TPP_OUTPUT_PREPROCESS) {
        ;
    } else if (0 == ret) {
        if (s->output_type == TPP_OUTPUT_MEMORY) {
#ifdef TPP_IS_NATIVE
            ret = tpp_run(s, argc, argv);
#endif
        } else {
            if (!s->outfile)
                s->outfile = default_outputfile(s, first_file);
            if (tpp_output_file(s, s->outfile))
                ret = 1;
            else {
                if (cache_key)
                    tpp_cache_store(cache_dir, cache_key, s->outfile);
                if (s->gen_deps)
                    gen_makedeps(s, s->outfile, s->deps_outfile);
            }
        }
    }

    if (s->do_bench && (n | t | ret) == 0)
        tpp_print_stats(s, getclock_ms() - start_time);
    tpp_delete(s);
    if (ret == 0 && n)
        goto redo; /* compile more files with -c */
    if (t)
        goto redo; /* run more tests with -dt -run */
    if (ppfp && ppfp != stdout)
        fclose(ppfp);
    return ret;
}
