# --------------------------------------------------------------------------
#
# T++ (Tiny C++ Compiler) Makefile
#

ifndef TOP
 TOP = .
 INCLUDED = no
endif

include $(TOP)/config.mak

ifeq (-$(PP)-$(G++_MAJOR)-$(findstring $(G++_MINOR),56789)-,-g++-4--)
 CFLAGS += -D_FORTIFY_SOURCE=0
endif

LIBTCPP = libtc++.a
LIBTCPP1 = libtc++1.a
LINK_LIBTCPP =
LIBS =
CFLAGS += -I$(TOP)
CFLAGS += $(CPPFLAGS)
VPATH = $(TOPSRC)

ifdef CONFIG_WIN32
 ifneq ($(CONFIG_static),yes)
  LIBTCPP = libtc++$(DLLSUF)
  LIBTCPPDEF = libtc++.def
 endif
 CFGWIN = -win
 NATIVE_TARGET = $(ARCH)-win$(if $(findstring arm,$(ARCH)),ce,32)
else
 LIBS=-lm
 ifneq ($(CONFIG_ldl),no)
  LIBS+=-ldl
 endif
 # make libtc++ as static or dynamic library?
 ifeq ($(CONFIG_static),no)
  LIBTCPP=libtc++$(DLLSUF)
  export LD_LIBRARY_PATH := $(CURDIR)/$(TOP)
  ifneq ($(CONFIG_rpath),no)
   LINK_LIBTCPP += -Wl,-rpath,"$(libdir)"
  endif
 endif
 CFGWIN =-unx
 NATIVE_TARGET = $(ARCH)
 ifdef CONFIG_OSX
  NATIVE_TARGET = $(ARCH)-osx
  LDFLAGS += -flat_namespace -undefined warning
  export MACOSX_DEPLOYMENT_TARGET := 10.2
 endif
endif

# run local version of t++ with local libraries and includes
T++FLAGS-unx = -B$(TOP) -I$(TOPSRC)/include -I$(TOPSRC) -I$(TOP)
T++FLAGS-win = -B$(TOPSRC)/win32 -I$(TOPSRC)/include -I$(TOPSRC) -I$(TOP) -L$(TOP)
T++FLAGS = $(T++FLAGS$(CFGWIN))
T++ = $(TOP)/t++$(EXESUF) $(T++FLAGS)
ifdef CONFIG_OSX
 T++FLAGS += -D_ANSI_SOURCE
endif

CFLAGS_P = $(CFLAGS) -pg -static -DCONFIG_TPP_STATIC -DTPP_PROFILE
LIBS_P = $(LIBS)
LDFLAGS_P = $(LDFLAGS)

CONFIG_$(ARCH) = yes
NATIVE_DEFINES_$(CONFIG_i386) += -DTPP_TARGET_I386
NATIVE_DEFINES_$(CONFIG_x86_64) += -DTPP_TARGET_X86_64
NATIVE_DEFINES_$(CONFIG_WIN32) += -DTPP_TARGET_PE
NATIVE_DEFINES_$(CONFIG_OSX) += -DTPP_TARGET_MACHO
NATIVE_DEFINES_$(CONFIG_uClibc) += -DTPP_UCLIBC
NATIVE_DEFINES_$(CONFIG_musl) += -DTPP_MUSL
NATIVE_DEFINES_$(CONFIG_libgcc) += -DCONFIG_USE_LIBGCC
NATIVE_DEFINES_$(CONFIG_selinux) += -DHAVE_SELINUX
NATIVE_DEFINES_$(CONFIG_arm) += -DTPP_TARGET_ARM
NATIVE_DEFINES_$(CONFIG_arm_eabihf) += -DTPP_ARM_EABI -DTPP_ARM_HARDFLOAT
NATIVE_DEFINES_$(CONFIG_arm_eabi) += -DTPP_ARM_EABI
NATIVE_DEFINES_$(CONFIG_arm_vfp) += -DTPP_ARM_VFP
NATIVE_DEFINES_$(CONFIG_arm64) += -DTPP_TARGET_ARM64
NATIVE_DEFINES += $(NATIVE_DEFINES_yes)

ifeq ($(INCLUDED),no)
# --------------------------------------------------------------------------
# running top Makefile

PROGS = t++$(EXESUF)
T++LIBS = $(LIBTCPP1) $(LIBTCPP) $(LIBTCPPDEF)
T++DOCS = t++.1 t++-doc.html t++-doc.info

all: $(PROGS) $(T++LIBS) $(T++DOCS)

# cross compiler targets to build
T++_X = i386 x86_64 i386-win32 x86_64-win32 x86_64-osx arm arm64 arm-wince c67
# T++_X += arm-fpa arm-fpa-ld arm-vfp arm-eabi

# cross libtc++1.a targets to build
LIBTCPP1_X = i386 x86_64 i386-win32 x86_64-win32 x86_64-osx arm arm64 arm-wince

PROGS_CROSS = $(foreach X,$(T++_X),$X-t++$(EXESUF))
LIBTCPP1_CROSS = $(foreach X,$(LIBTCPP1_X),$X-libtc++1.a)

# build cross compilers & libs
cross: $(LIBTCPP1_CROSS) $(PROGS_CROSS)

# build specific cross compiler & lib
cross-%: %-t++$(EXESUF) %-libtc++1.a ;

install: ; @$(MAKE) --no-print-directory install$(CFGWIN)
install-strip: ; @$(MAKE) --no-print-directory install$(CFGWIN) CONFIG_strip=yes
uninstall: ; @$(MAKE) --no-print-directory uninstall$(CFGWIN)

ifdef CONFIG_cross
all : cross
endif

# --------------------------------------------

T = $(or $(CROSS_TARGET),$(NATIVE_TARGET),unknown)
X = $(if $(CROSS_TARGET),$(CROSS_TARGET)-)

DEF-i386        = -DTPP_TARGET_I386
DEF-x86_64      = -DTPP_TARGET_X86_64
DEF-i386-win32  = -DTPP_TARGET_PE -DTPP_TARGET_I386
DEF-x86_64-win32= -DTPP_TARGET_PE -DTPP_TARGET_X86_64
DEF-x86_64-osx  = -DTPP_TARGET_MACHO -DTPP_TARGET_X86_64
DEF-arm-wince   = -DTPP_TARGET_PE -DTPP_TARGET_ARM -DTPP_ARM_EABI -DTPP_ARM_VFP -DTPP_ARM_HARDFLOAT
DEF-arm64       = -DTPP_TARGET_ARM64
DEF-c67         = -DTPP_TARGET_C67 -w # disable warnigs
DEF-arm-fpa     = -DTPP_TARGET_ARM
DEF-arm-fpa-ld  = -DTPP_TARGET_ARM -DLDOUBLE_SIZE=12
DEF-arm-vfp     = -DTPP_TARGET_ARM -DTPP_ARM_VFP
DEF-arm-eabi    = -DTPP_TARGET_ARM -DTPP_ARM_VFP -DTPP_ARM_EABI
DEF-arm-eabihf  = -DTPP_TARGET_ARM -DTPP_ARM_VFP -DTPP_ARM_EABI -DTPP_ARM_HARDFLOAT
DEF-arm         = $(DEF-arm-eabihf)
DEF-$(NATIVE_TARGET) = $(NATIVE_DEFINES)

DEFINES += $(DEF-$T) $(DEF-all)
DEFINES += $(if $(ROOT-$T),-DCONFIG_SYSROOT="\"$(ROOT-$T)\"")
DEFINES += $(if $(CRT-$T),-DCONFIG_TPP_CRTPREFIX="\"$(CRT-$T)\"")
DEFINES += $(if $(LIB-$T),-DCONFIG_TPP_LIBPATHS="\"$(LIB-$T)\"")
DEFINES += $(if $(INC-$T),-DCONFIG_TPP_SYSINCLUDEPATHS="\"$(INC-$T)\"")
DEFINES += $(DEF-$(or $(findstring win,$T),unx))

ifneq ($(X),)
ifeq ($(CONFIG_WIN32),yes)
DEF-win += -DTPP_LIBTCPP1="\"$(X)libtc++1.a\""
DEF-unx += -DTPP_LIBTCPP1="\"lib/$(X)libtc++1.a\""
else
DEF-all += -DTPP_LIBTCPP1="\"$(X)libtc++1.a\""
DEF-win += -DCONFIG_TPPDIR="\"$(t++dir)/win32\""
endif
endif

# include custom configuration (see make help)
-include config-extra.mak

CORE_FILES = t++.c t++tools.c libtc++.c t++pp.c t++gen.c t++elf.c t++asm.c t++run.c
CORE_FILES += t++.h config.h libtc++.h t++tok.h
i386_FILES = $(CORE_FILES) i386-gen.c i386-link.c i386-asm.c i386-asm.h i386-tok.h
i386-win32_FILES = $(i386_FILES) t++pe.c
x86_64_FILES = $(CORE_FILES) x86_64-gen.c x86_64-link.c i386-asm.c x86_64-asm.h
x86_64-win32_FILES = $(x86_64_FILES) t++pe.c
x86_64-osx_FILES = $(x86_64_FILES)
arm_FILES = $(CORE_FILES) arm-gen.c arm-link.c arm-asm.c
arm-wince_FILES = $(arm_FILES) t++pe.c
arm64_FILES = $(CORE_FILES) arm64-gen.c arm64-link.c
c67_FILES = $(CORE_FILES) c67-gen.c c67-link.c t++coff.c

# libtc++ sources
LIBTCPP_SRC = $(filter-out t++.c t++tools.c,$(filter %.c,$($T_FILES)))

ifeq ($(ONE_SOURCE),yes)
LIBTCPP_OBJ = $(X)libtc++.o
LIBTCPP_INC = $($T_FILES)
T++_FILES = $(X)t++.o
t++.o : DEFINES += -DONE_SOURCE=0
else
LIBTCPP_OBJ = $(patsubst %.c,$(X)%.o,$(LIBTCPP_SRC))
LIBTCPP_INC = $(filter %.h %-gen.c %-link.c,$($T_FILES))
T++_FILES = $(X)t++.o $(LIBTCPP_OBJ)
$(T++_FILES) : DEFINES += -DONE_SOURCE=0
endif

# target specific object rule
$(X)%.o : %.c $(LIBTCPP_INC)
	$(PP) -o $@ -c $< $(DEFINES) $(CFLAGS)

# additional dependencies
$(X)t++.o : t++tools.c

# Host T++ tools
t++$(EXESUF): t++.o $(LIBTCPP)
	$(PP) -o $@ $^ $(LIBS) $(LDFLAGS) $(LINK_LIBTCPP)

# Cross T++ toolchains
%-t++$(EXESUF): FORCE
	@$(MAKE) --no-print-directory $@ CROSS_TARGET=$* ONE_SOURCE=$(or $(ONE_SOURCE),yes)

$(CROSS_TARGET)-t++$(EXESUF): $(T++_FILES)
	$(PP) -o $@ $^ $(LIBS) $(LDFLAGS)

# profiling version
tpp_p$(EXESUF): $($T_FILES)
	$(PP) -o $@ $< $(DEFINES) $(CFLAGS_P) $(LIBS_P) $(LDFLAGS_P)

# static libtc++ library
libtc++.a: $(LIBTCPP_OBJ)
	$(AR) rcs $@ $^

# dynamic libtc++ library
libtc++.so: $(LIBTCPP_OBJ)
	$(PP) -shared -Wl,-soname,$@ -o $@ $^ $(LDFLAGS)

libtc++.so: CFLAGS+=-fPIC
libtc++.so: LDFLAGS+=-fPIC

# windows dynamic libtc++ library
libtc++.dll : $(LIBTCPP_OBJ)
	$(PP) -shared -o $@ $^ $(LDFLAGS)
libtc++.dll : DEFINES += -DLIBTCPP_AS_DLL

# import file for windows libtc++.dll
libtc++.def : libtc++.dll t++$(EXESUF)
	$(XT++) -impdef $< -o $@
XT++ ?= ./t++$(EXESUF)

# T++ runtime libraries
libtc++1.a : t++$(EXESUF) FORCE
	@$(MAKE) -C lib DEFINES='$(DEF-$T)'

# Cross libtc++1.a
%-libtc++1.a : %-t++$(EXESUF) FORCE
	@$(MAKE) -C lib DEFINES='$(DEF-$*)' CROSS_TARGET=$*

.PRECIOUS: %-libtc++1.a
FORCE:

# --------------------------------------------------------------------------
# documentation and man page
t++-doc.html: t++-doc.texi
	makeinfo --no-split --html --number-sections -o $@ $< || true

t++.1: t++-doc.texi
	$(TOPSRC)/texi2pod.pl $< t++.pod \
	&& pod2man --section=1 --center="T++" --release="$(VERSION)" t++.pod >tmp.1 \
	&& mv tmp.1 $@ || rm -f tmp.1

t++-doc.info: t++-doc.texi
	makeinfo $< || true

# --------------------------------------------------------------------------
# install

INSTALL = install -m644
INSTALLBIN = install -m755 $(STRIP_$(CONFIG_strip))
STRIP_yes = -s

LIBTCPP1_W = $(filter %-win32-libtc++1.a %-wince-libtc++1.a,$(LIBTCPP1_CROSS))
LIBTCPP1_U = $(filter-out $(LIBTCPP1_W),$(LIBTCPP1_CROSS))
IB = $(if $1,mkdir -p $2 && $(INSTALLBIN) $1 $2)
IBw = $(call IB,$(wildcard $1),$2)
IF = $(if $1,mkdir -p $2 && $(INSTALL) $1 $2)
IFw = $(call IF,$(wildcard $1),$2)
IR = mkdir -p $2 && cp -r $1/. $2

# install progs & libs
install-unx:
	$(call IBw,$(PROGS) $(PROGS_CROSS),"$(bindir)")
	$(call IFw,$(LIBTCPP1) $(LIBTCPP1_U),"$(t++dir)")
	$(call IF,$(TOPSRC)/include/*.h $(TOPSRC)/t++lib.h,"$(t++dir)/include")
	$(call $(if $(findstring .so,$(LIBTCPP)),IBw,IFw),$(LIBTCPP),"$(libdir)")
	$(call IF,$(TOPSRC)/libtc++.h,"$(includedir)")
	$(call IFw,t++.1,"$(mandir)/man1")
	$(call IFw,t++-doc.info,"$(infodir)")
	$(call IFw,t++-doc.html,"$(docdir)")
ifneq "$(wildcard $(LIBTCPP1_W))" ""
	$(call IFw,$(TOPSRC)/win32/lib/*.def $(LIBTCPP1_W),"$(t++dir)/win32/lib")
	$(call IR,$(TOPSRC)/win32/include,"$(t++dir)/win32/include")
	$(call IF,$(TOPSRC)/include/*.h $(TOPSRC)/t++lib.h,"$(t++dir)/win32/include")
endif

# uninstall
uninstall-unx:
	@rm -fv $(foreach P,$(PROGS) $(PROGS_CROSS),"$(bindir)/$P")
	@rm -fv "$(libdir)/libtc++.a" "$(libdir)/libtc++.so" "$(includedir)/libtc++.h"
	@rm -fv "$(mandir)/man1/t++.1" "$(infodir)/t++-doc.info"
	@rm -fv "$(docdir)/t++-doc.html"
	rm -r "$(t++dir)"

# install progs & libs on windows
install-win:
	$(call IBw,$(PROGS) $(PROGS_CROSS) $(subst libtc++.a,,$(LIBTCPP)),"$(bindir)")
	$(call IF,$(TOPSRC)/win32/lib/*.def,"$(t++dir)/lib")
	$(call IFw,libtc++1.a $(LIBTCPP1_W),"$(t++dir)/lib")
	$(call IF,$(TOPSRC)/include/*.h $(TOPSRC)/t++lib.h,"$(t++dir)/include")
	$(call IR,$(TOPSRC)/win32/include,"$(t++dir)/include")
	$(call IR,$(TOPSRC)/win32/examples,"$(t++dir)/examples")
	$(call IF,$(TOPSRC)/tests/libtc++_test.c,"$(t++dir)/examples")
	$(call IFw,$(TOPSRC)/libtc++.h $(subst .dll,.def,$(LIBTCPP)),"$(libdir)")
	$(call IFw,$(TOPSRC)/win32/t++-win32.txt t++-doc.html,"$(docdir)")
ifneq "$(wildcard $(LIBTCPP1_U))" ""
	$(call IFw,$(LIBTCPP1_U),"$(t++dir)/lib")
	$(call IF,$(TOPSRC)/include/*.h $(TOPSRC)/t++lib.h,"$(t++dir)/lib/include")
endif

# the msys-git shell works to configure && make except it does not have install
ifeq "$(and $(CONFIG_WIN32),$(shell which install >/dev/null 2>&1 || echo no))" "no"
install-win : INSTALL = cp
install-win : INSTALLBIN = cp
endif

# uninstall on windows
uninstall-win:
	@rm -fv $(foreach P,$(PROGS) $(PROGS_CROSS) libtc++.dll,"$(bindir)/$P")
	@rm -fv $(foreach F,t++-doc.html t++-win32.txt,"$(docdir)/$F")
	@rm -fv $(foreach F,libtc++.h libtc++.def libtc++.a,"$(libdir)/$F")
	rm -r "$(t++dir)"

# --------------------------------------------------------------------------
# other stuff

TAGFILES = *.[ch] include/*.h lib/*.[chS]
tags : ; ctags $(TAGFILES)
# cannot have both tags and TAGS on windows
ETAGS : ; etags $(TAGFILES)

# create release tarball from *current* git branch (including t++-doc.html
# and converting two files to CRLF)
T++-VERSION = t++-$(VERSION)
tar:    t++-doc.html
	mkdir $(T++-VERSION)
	( cd $(T++-VERSION) && git --git-dir ../.git checkout -f )
	cp t++-doc.html $(T++-VERSION)
	for f in t++-win32.txt build-t++.bat ; do \
	    cat win32/$$f | sed 's,\(.*\),\1\r,g' > $(T++-VERSION)/win32/$$f ; \
	done
	tar cjf $(T++-VERSION).tar.bz2 $(T++-VERSION)
	rm -rf $(T++-VERSION)
	git reset

config.mak:
	$(if $(wildcard $@),,@echo "Please run ./configure." && exit 1)

# run all tests
test:
	$(MAKE) -C tests
# run test(s) from tests2 subdir (see make help)
tests2.%:
	$(MAKE) -C tests/tests2 $@

clean:
	rm -f t++$(EXESUF) tpp_p$(EXESUF) *-t++$(EXESUF) t++.pod
	rm -f  *~ *.o *.a *.so* *.out *.log lib*.def *.exe *.dll a.out tags TAGS
	@$(MAKE) -C lib $@
	@$(MAKE) -C tests $@

distclean: clean
	rm -f config.h config.mak config.texi t++.1 t++-doc.info t++-doc.html

.PHONY: all clean test tar tags ETAGS distclean install uninstall FORCE

help:
	@echo "make"
	@echo "   build native compiler (from separate objects)"
	@echo ""
	@echo "make cross"
	@echo "   build cross compilers (from one source)"
	@echo ""
	@echo "make ONE_SOURCE=yes / no"
	@echo "   force building from one source / separate objects"
	@echo ""
	@echo "make cross-TARGET"
	@echo "   build one specific cross compiler for 'TARGET', as in"
	@echo "   $(T++_X)"
	@echo ""
	@echo "Custom configuration:"
	@echo "   The makefile includes a file 'config-extra.mak' if it is present."
	@echo "   This file may contain some custom configuration.  For example:"
	@echo ""
	@echo "      NATIVE_DEFINES += -D..."
	@echo ""
	@echo "   Or for example to configure the search paths for a cross-compiler"
	@echo "   that expects the linux files in <t++dir>/i386-linux:"
	@echo ""
	@echo "      ROOT-i386 = {B}/i386-linux"
	@echo "      CRT-i386  = {B}/i386-linux/usr/lib"
	@echo "      LIB-i386  = {B}/i386-linux/lib:{B}/i386-linux/usr/lib"
	@echo "      INC-i386  = {B}/lib/include:{B}/i386-linux/usr/include"
	@echo "      DEF-i386  += -D__linux__"
	@echo ""
	@echo "make test"
	@echo "   run all tests"
	@echo ""
	@echo "make tests2.all / make tests2.37 / make tests2.37+"
	@echo "   run all/single test(s) from tests2, optionally update .expect"
	@echo ""
	@echo "Other supported make targets:"
	@echo "   install install-strip tags ETAGS tar clean distclean help"
	@echo ""

# --------------------------------------------------------------------------
endif # ($(INCLUDED),no)
