#ifndef LIBTCPP_H
#define LIBTCPP_H

#ifndef LIBTCPPAPI
# define LIBTCPPAPI
#endif

#ifdef __cplusplus
extern "C" {
#endif

struct TPPState;

typedef struct TPPState TPPState;

/* create a new T++ compilation context */
LIBTCPPAPI TPPState *tpp_new(void);

/* free a T++ compilation context */
LIBTCPPAPI void tpp_delete(TPPState *s);

/* set CONFIG_TPPDIR at runtime */
LIBTCPPAPI void tpp_set_lib_path(TPPState *s, const char *path);

/* set error/warning display callback */
LIBTCPPAPI void tpp_set_error_func(TPPState *s, void *error_opaque,
    void (*error_func)(void *opaque, const char *msg));

/* set options as from command line (multiple supported) */
LIBTCPPAPI void tpp_set_options(TPPState *s, const char *str);

/*****************************/
/* preprocessor */

/* add include path */
LIBTCPPAPI int tpp_add_include_path(TPPState *s, const char *pathname);

/* add in system include path */
LIBTCPPAPI int tpp_add_sysinclude_path(TPPState *s, const char *pathname);

/* define preprocessor symbol 'sym'. Can put optional value */
LIBTCPPAPI void tpp_define_symbol(TPPState *s, const char *sym, const char *value);

/* undefine preprocess symbol 'sym' */
LIBTCPPAPI void tpp_undefine_symbol(TPPState *s, const char *sym);

/*****************************/
/* compiling */

/* add a file (C file, dll, object, library, ld script). Return -1 if error. */
LIBTCPPAPI int tpp_add_file(TPPState *s, const char *filename);

/* compile a string containing a C source. Return -1 if error. */
LIBTCPPAPI int tpp_compile_string(TPPState *s, const char *buf);

/*****************************/
/* linking commands */

/* set output type. MUST BE CALLED before any compilation */
LIBTCPPAPI int tpp_set_output_type(TPPState *s, int output_type);
#define TPP_OUTPUT_MEMORY   1 /* output will be run in memory (default) */
#define TPP_OUTPUT_EXE      2 /* executable file */
#define TPP_OUTPUT_DLL      3 /* dynamic library */
#define TPP_OUTPUT_OBJ      4 /* object file */
#define TPP_OUTPUT_PREPROCESS 5 /* only preprocess (used internally) */

/* equivalent to -Lpath option */
LIBTCPPAPI int tpp_add_library_path(TPPState *s, const char *pathname);

/* the library name is the same as the argument of the '-l' option */
LIBTCPPAPI int tpp_add_library(TPPState *s, const char *libraryname);

/* add a symbol to the compiled program */
LIBTCPPAPI int tpp_add_symbol(TPPState *s, const char *name, const void *val);

/* output an executable, library or object file. DO NOT call
   tpp_relocate() before. */
LIBTCPPAPI int tpp_output_file(TPPState *s, const char *filename);

/* link and run main() function and return its value. DO NOT call
   tpp_relocate() before. */
LIBTCPPAPI int tpp_run(TPPState *s, int argc, char **argv);

/* do all relocations (needed before using tpp_get_symbol()) */
LIBTCPPAPI int tpp_relocate(TPPState *s1, void *ptr);
/* possible values for 'ptr':
   - TPP_RELOCATE_AUTO : Allocate and manage memory internally
   - NULL              : return required memory size for the step below
   - memory address    : copy code to memory passed by the caller
   returns -1 if error. */
#define TPP_RELOCATE_AUTO (void*)1

/* return symbol value or NULL if not found */
LIBTCPPAPI void *tpp_get_symbol(TPPState *s, const char *name);

#ifdef __cplusplus
}
#endif

#endif
