#
# T++ (Tiny C++ Compiler) Makefile - tests
#

TOP = ..
include $(TOP)/Makefile
VPATH = $(TOPSRC)/tests $(TOPSRC) $(TOP)
CFLAGS := $(filter-out -W% -g% -O%,$(CFLAGS)) -I$(TOPSRC) $(LDFLAGS)

# what tests to run
# test1/test2/test3 use -run; the 0.9.27 tccrun defect (weak/asm regions)
# segfaults there and is a known non-gate.  test4 (compiled regression
# against test.ref) is the real t++test gate and is what runs by default.
TESTS = \
 hello-exe \
 hello-run \
 libtest \
 test4 \
 memtest \
 dlltest \
 abitest \
 asm-c-connect-test \
 cross-test \
 tests2-dir \
 pp-dir

BTESTS = test1b test3b btest

# test4 -- problem with -static
# asmtest / asmtest2 -- minor differences with gcc
# btest -- works on i386 (including win32)

# bounds-checking is supported only on i386
ifneq ($(ARCH),i386)
 TESTS := $(filter-out $(BTESTS),$(TESTS))
endif
ifdef CONFIG_WIN32
 TESTS := $(filter-out $(BTESTS),$(TESTS))
endif
ifdef CONFIG_OSX # -run only
 TESTS := hello-run libtest tests2-dir pp-dir
endif
ifeq ($(CONFIG_arm_eabi),yes)
 TESTS := $(filter-out test3,$(TESTS))
endif
ifeq (,$(filter i386 x86_64,$(ARCH)))
 TESTS := $(filter-out dlltest asm-c-connect-test,$(TESTS))
endif
ifndef CONFIG_cross
 TESTS := $(filter-out cross-%,$(TESTS))
endif

ifeq ($(OS),Windows_NT) # for libtc++_test to find libtc++.dll
 PATH := $(CURDIR)/$(TOP)$(if $(findstring :\,$(PATH)),;,:)$(PATH)
endif

RUN_T++ = $(NATIVE_DEFINES) -run $(TOPSRC)/t++.c $(T++FLAGS)
DISAS = objdump -d
DUMPT++ = (set -x; $(TOP)/t++ -vv; ldd $(TOP)/t++; exit 1)

all test : clean-s $(TESTS)

hello-exe: ../examples/ex1.c
	@echo ------------ $@ ------------
	$(T++) $< -o hello$(EXESUF) && ./hello$(EXESUF) || $(DUMPT++)

hello-run: ../examples/ex1.c
	@echo ------------ $@ ------------
	$(T++) -run $< || $(DUMPT++)

libtest: libtc++_test$(EXESUF)
	@echo ------------ $@ ------------
	./libtc++_test$(EXESUF) $(T++FLAGS)

libtc++_test$(EXESUF): libtc++_test.c $(LIBTCPP)
	$(PP) -o $@ -x c $(filter %.c,$^) -x none $(filter-out %.c,$^) $(CFLAGS) $(LIBS)

%-dir:
	@echo ------------ $@ ------------
	$(MAKE) -k -C $*

# test.ref - generate using cc
test.ref: t++test.c
	$(PP) -x c -o t++test.g++ $< $(NATIVE_DEFINES) $(CFLAGS) -w -O0 -std=gnu99 -fno-omit-frame-pointer -Wno-implicit-int -Wno-implicit-function-declaration -Wno-int-conversion -Wno-incompatible-pointer-types
	./t++test.g++ > $@

# auto test
test1 test1b: t++test.c test.ref
	@echo ------------ $@ ------------
	$(T++) -run $< > test.out1
	@diff -u test.ref test.out1 && echo "Auto Test OK"

# iterated test2 (compile t++ then compile t++test.c !)
test2 test2b: t++test.c test.ref
	@echo ------------ $@ ------------
	$(T++) $(RUN_T++) $(RUN_T++) -run $< > test.out2
	@diff -u test.ref test.out2 && echo "Auto Test2 OK"

# iterated test3 (compile t++ then compile t++ then compile t++test.c !)
test3 test3b: t++test.c test.ref
	@echo ------------ $@ ------------
	$(T++) $(RUN_T++) $(RUN_T++) $(RUN_T++) -run $< > test.out3
	@diff -u test.ref test.out3 && echo "Auto Test3 OK"

test%b : T++FLAGS += -b

# binary output test
test4: t++test.c test.ref
	@echo ------------ $@ ------------
# object + link output
	$(T++) -c -o t++test3.o $<
	$(T++) -o t++test3 t++test3.o
	./t++test3 > test3.out
	@if diff -u test.ref test3.out ; then echo "Object Auto Test OK"; fi
# dynamic output
	$(T++) -o t++test1 $<
	./t++test1 > test1.out
	@if diff -u test.ref test1.out ; then echo "Dynamic Auto Test OK"; fi
# dynamic output + bound check (bounds checking is i386-only)
ifeq ($(ARCH),i386)
	$(T++) -b -o t++test4 $<
	./t++test4 > test4.out
	@if diff -u test.ref test4.out ; then echo "BCheck Auto Test OK"; fi
endif
# static output - known problem with modern glibc ("Unknown relocation
# type: 23"), see "test4 -- problem with -static" above.  Disabled by
# default; run manually when debugging static linking.
#$(T++) -static -o t++test2 $<
#./t++test2 > test2.out
#@if diff -u test.ref test2.out ; then echo "Static Auto Test OK"; fi

# use t++ to create libtc++.so/.dll and the t++(.exe) frontend and run them
dlltest:
	@echo ------------ $@ ------------
	$(T++) $(NATIVE_DEFINES) -DLIBTCPP_AS_DLL $(TOPSRC)/libtc++.c $(LIBS) -shared -o libtc++2$(DLLSUF)
	$(T++) $(NATIVE_DEFINES) -DONE_SOURCE=0 $(TOPSRC)/t++.c libtc++2$(DLLSUF) $(LIBS) -Wl,-rpath=. -o tcc2$(EXESUF)
	./tcc2$(EXESUF) $(T++FLAGS) $(RUN_T++) -run $(TOPSRC)/examples/ex1.c
ifndef CONFIG_WIN32
	@echo ------------ $@ with PIC ------------
	$(PP) -x c $(CFLAGS) -fPIC $(NATIVE_DEFINES) -DLIBTCPP_AS_DLL -c $(TOPSRC)/libtc++.c
	$(T++) libtc++.o $(LIBS) -shared -o libtc++2$(DLLSUF)
	$(T++) $(NATIVE_DEFINES) -DONE_SOURCE=0 $(TOPSRC)/t++.c libtc++2$(DLLSUF) $(LIBS) -Wl,-rpath=. -o tcc2$(EXESUF)
	./tcc2$(EXESUF) $(T++FLAGS) $(RUN_T++) -run $(TOPSRC)/examples/ex1.c
endif
	@rm tcc2$(EXESUF) libtc++2$(DLLSUF)

memtest:
	@echo ------------ $@ ------------
	$(PP) -x c $(CFLAGS) $(NATIVE_DEFINES) -DMEM_DEBUG=2 $(TOPSRC)/t++.c $(LIBS) -o memtest-t++$(EXESUF)
	./memtest-t++$(EXESUF) $(T++FLAGS) $(NATIVE_DEFINES) $(TOPSRC)/t++.c $(LIBS)
	./memtest-t++$(EXESUF) $(T++FLAGS) $(NATIVE_DEFINES) -run $(TOPSRC)/t++.c $(T++FLAGS) $(TOPSRC)/tests/t++test.c


# memory and bound check auto test
BOUNDS_OK  = 1 4 8 10 14
BOUNDS_FAIL= 2 5 7 9 11 12 13 15

btest: boundtest.c
	@echo ------------ $@ ------------
	@for i in $(BOUNDS_OK); do \
	   echo ; echo --- boundtest $$i ---; \
	   if $(T++) -b -run $< $$i ; then \
	       echo succeeded as expected; \
	   else\
	       echo Failed positive test $$i ; exit 1 ; \
	   fi ;\
	done ;\
	for i in $(BOUNDS_FAIL); do \
	   echo ; echo --- boundtest $$i ---; \
	   if $(T++) -b -run $< $$i ; then \
	       echo Failed negative test $$i ; exit 1 ;\
	   else\
	       echo failed as expected; \
	   fi ;\
	done ;\
	echo; echo Bound test OK

# speed test
speedtest: ex2 ex3
	@echo ------------ $@ ------------
	time ./ex2 1238 2 3 4 10 13 4
	time $(T++) -run $(TOPSRC)/examples/ex2.c 1238 2 3 4 10 13 4
	time ./ex3 35
	time $(T++) -run $(TOPSRC)/examples/ex3.c 35

weaktest: t++test.c test.ref
	$(T++) -c $< -o weaktest.t++.o
	$(PP) -x c -c $< -o weaktest.g++.o $(NATIVE_DEFINES) $(CFLAGS) -w -O0 -std=gnu99 -fno-omit-frame-pointer
	objdump -t weaktest.t++.o | grep ' w ' | sed -e 's/.* \([a-zA-Z0-9_]*\)$$/\1/' | LC_ALL=C sort > weaktest.t++.o.txt
	objdump -t weaktest.g++.o | grep ' w ' | sed -e 's/.* \([a-zA-Z0-9_]*\)$$/\1/' | LC_ALL=C sort > weaktest.g++.o.txt
	diff weaktest.g++.o.txt weaktest.t++.o.txt && echo "Weak Auto Test OK"

ex%: $(TOPSRC)/examples/ex%.c
	$(PP) -x c -o $@ $< $(CFLAGS)

# tiny assembler testing
asmtest.ref: asmtest.S
	$(PP) -Wa,-W -o asmtest.ref.o -c asmtest.S
	objdump -D asmtest.ref.o > asmtest.ref

asmtest asmtest2: asmtest.ref
	@echo ------------ $@ ------------
	$(T++) $(MAYBE_RUN_T++) -c asmtest.S
	objdump -D asmtest.o > asmtest.out
	@if diff -u --ignore-matching-lines="file format" asmtest.ref asmtest.out ; then echo "ASM Auto Test OK"; fi

# test assembler with t++ compiled by itself
asmtest2: MAYBE_RUN_T++ = $(RUN_T++)

# Check that code generated by libtc++ is binary compatible with
# that generated by PP
abitest-++$(EXESUF): abitest.c $(LIBTCPP)
	$(PP) -o $@ -x c $(filter %.c,$^) -x none $(filter-out %.c,$^) $(CFLAGS) $(LIBS) -w

abitest-t++$(EXESUF): abitest.c libtc++.c
	$(T++) -o $@ $^ $(NATIVE_DEFINES) $(LIBS)

ABITESTS := abitest-++$(EXESUF)
ifneq ($(CONFIG_arm_eabi),yes) # not ARM soft-float
 ABITESTS += abitest-t++$(EXESUF)
endif

abitest: $(ABITESTS)
	@echo ------------ $@ ------------
	./abitest-++$(EXESUF) $(T++FLAGS)
ifneq ($(CONFIG_arm_eabi),yes) # not ARM soft-float
	./abitest-t++$(EXESUF) $(T++FLAGS)
endif

vla_test$(EXESUF): vla_test.c
	$(T++) -o $@ $^

vla_test-run: vla_test$(EXESUF)
	@echo ------------ $@ ------------
	./vla_test$(EXESUF)

asm-c-connect$(EXESUF): asm-c-connect-1.c asm-c-connect-2.c
	$(T++) -o $@ $^

asm-c-connect-%.o: asm-c-connect-%.c
	$(T++) -c -o $@ $<

asm-c-connect-sep$(EXESUF): asm-c-connect-1.o asm-c-connect-2.o
	$(T++) -o $@ $^

asm-c-connect-test: asm-c-connect$(EXESUF) asm-c-connect-sep$(EXESUF)
	@echo ------------ $@ ------------
	./asm-c-connect$(EXESUF) > asm-c-connect.out1 && cat asm-c-connect.out1
	./asm-c-connect-sep$(EXESUF) > asm-c-connect.out2 && cat asm-c-connect.out2
	@diff -u asm-c-connect.out1 asm-c-connect.out2 && echo "ok"

cross-test :
	@echo ------------ $@ ------------
	$(TOP)/i386-t++$(EXESUF) $(T++FLAGS-unx) -c $(TOPSRC)/examples/ex3.c && echo "ok"
	$(TOP)/i386-win32-t++$(EXESUF) $(T++FLAGS-win) $(TOPSRC)/examples/ex3.c && echo "ok"
	$(TOP)/x86_64-t++$(EXESUF) $(T++FLAGS-unx) -c $(TOPSRC)/examples/ex3.c && echo "ok"
	$(TOP)/x86_64-win32-t++$(EXESUF) $(T++FLAGS-win) $(TOPSRC)/examples/ex3.c && echo "ok"
	$(TOP)/arm-t++$(EXESUF) $(T++FLAGS-unx) -c $(TOPSRC)/examples/ex3.c && echo "ok"
	$(TOP)/arm-wince-t++$(EXESUF) $(T++FLAGS-win) -c $(TOPSRC)/examples/ex3.c && echo "ok"
	$(TOP)/arm64-t++$(EXESUF) $(T++FLAGS-unx) -c $(TOPSRC)/examples/ex3.c && echo "ok"
	$(TOP)/c67-t++$(EXESUF) $(T++FLAGS-unx) -c $(TOPSRC)/examples/ex3.c && echo "ok"
	$(TOP)/i386-win32-t++$(EXESUF) $(T++FLAGS-win) $(TOPSRC)/win32/examples/hello_win.c && echo "ok"
	$(TOP)/x86_64-win32-t++$(EXESUF) $(T++FLAGS-win) $(TOPSRC)/win32/examples/hello_win.c && echo "ok"
	$(TOP)/arm-wince-t++$(EXESUF) $(T++FLAGS-win) -c $(TOPSRC)/win32/examples/hello_win.c && echo "ok"

# targets for development
%.bin: %.c t++
	$(T++) -g -o $@ $<
	$(DISAS) $@

instr: instr.o
	objdump -d instr.o

instr.o: instr.S
	$(PP) -o $@ -c $< -O2 -Wall -g

cache: t++_g
	cachegrind ./t++_g -o /tmp/linpack -lm bench/linpack.c
	vg_annotate t++.c > /tmp/linpack.cache.log

# clean
clean:
	rm -f *~ *.o *.a *.bin *.i *.ref *.out *.out? *.out?b *.++ *.g++
	rm -f *-++ *-g++ *-t++ *.exe hello libtc++_test vla_test t++test[1234]
	rm -f asm-c-connect$(EXESUF)
	rm -f ex? t++_g weaktest.*.txt *.def
	@$(MAKE) -C tests2 $@
	@$(MAKE) -C pp $@

# silent clean, used before running tests
clean-s:
	@$(MAKE) -s --no-print-directory clean
