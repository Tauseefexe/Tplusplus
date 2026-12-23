@echo off
setlocal
REM ==============================================================
REM  T++ - The Tiny C++ Compiler : Windows build
REM  Copyright (c) 2026 Tauseef Ahmad Umar  (dr.tauseefumar@gmail.com)
REM  Based on TCC by Fabrice Bellard (LGPL v2.1)
REM
REM  Compiler priority (first one found on PATH is used):
REM    1) g++    2) clang    3) msvc (cl)    4) tcc
REM    5) manual:  build.bat -c "your-compiler your-flags"
REM
REM  Options:
REM    build.bat              auto-detect, max safe optimization
REM    build.bat -nolto       skip the link-time-optimization attempt
REM    build.bat -c "cmd"     use exactly this compiler command
REM    build.bat -clean       remove all build outputs
REM
REM  Optimization policy: the highest optimization level that cannot
REM  change program results.  NO -Ofast / -ffast-math (they relax
REM  IEEE semantics).  -fno-strict-aliasing is required by the T++
REM  source for correct code.  g++/clang use -march=native (tuned to
REM  this PC) and try -flto first, falling back automatically.
REM ==============================================================

cd /d "%~dp0win32"
if errorlevel 1 (
    echo [ERROR] win32 folder not found.
    pause
    exit /b 1
)

set "LTO=1"
set "MANUAL="

:args
if /i "%~1"=="-clean" goto :do_clean
if /i "%~1"=="-nolto" ( set "LTO=0" & shift & goto :args )
if /i "%~1"=="-c" ( set "MANUAL=%~2" & shift & shift & goto :args )
if not "%~1"=="" (
    echo [ERROR] unknown option "%~1"
    pause
    exit /b 1
)

if defined MANUAL goto :manual

echo Detecting compiler (g++ ^> clang ^> msvc ^> tcc) ...
where g++ >nul 2>nul && goto :use_gpp
where clang >nul 2>nul && goto :use_clang
where cl >nul 2>nul && goto :use_cl
where tcc >nul 2>nul && goto :use_tpp
echo.
echo [ERROR] No supported compiler found on PATH.
echo.
echo   1. g++   : install MSYS2 from https://msys2.org then run:
echo              pacman -S mingw-w64-ucrt-x86_64-gcc
echo   2. clang : install LLVM from https://releases.llvm.org
echo   3. msvc  : install Visual Studio Build Tools, use a
echo              "Developer Command Prompt"
echo   4. t++   : any working t++ on PATH
echo   5. manual: build.bat -c "your-compiler your-flags"
pause
exit /b 1

:use_gpp
set "PP=g++"
set "CF=-O3 -march=native -fno-strict-aliasing -static-libg++ -s"
echo Using g++   : %PP% %CF%  plus -flto if it works
goto :build

:use_clang
set "PP=clang"
set "CF=-O3 -march=native -fno-strict-aliasing -s"
echo Using clang : %PP% %CF%  plus -flto if it works
goto :build

:use_cl
echo Using msvc  : cl /O2 /GL  (link: /LTCG /opt:ref,icf)
goto :build_cl

:use_tpp
set "PP=tcc"
set "CF="
set "LTO=0"
echo Using tcc   : tcc
goto :build_raw

:manual
echo Using manual: %MANUAL%
set "PP=%MANUAL%"
set "CF="
goto :build_raw

:build
del /q t++.exe 2>nul
if "%LTO%"=="1" (
    echo Trying link-time optimization build ...
    call build-t++.bat -c "%PP% %CF% -flto"
    if not errorlevel 1 goto :verify
    echo LTO build failed - retrying without -flto ...
    del /q *.o *.obj 2>nul
)
:build_raw
del /q t++.exe 2>nul
call build-t++.bat -c "%PP% %CF%"
if errorlevel 1 goto :fail
:verify
if errorlevel 1 goto :fail
if not exist t++.exe goto :fail
if not exist "lib\libtc++1-64.a" goto :fail
if not exist "lib\libtc++1-32.a" goto :fail
goto :ok

:build_cl
del /q t++.exe 2>nul
call build-t++.bat -c cl
if errorlevel 1 goto :fail
goto :verify

:ok
copy /y t++.exe "%~dp0t++.exe" >nul
if exist libtc++.dll copy /y libtc++.dll "%~dp0libtc++.dll" >nul
echo.
echo ==========================================================
echo  SUCCESS! Built with maximum safe optimization.
echo.
echo    %~dp0t++.exe
echo.
echo  Keep libtc++.dll next to t++.exe when you move it around.
echo  Try it:   t++.exe -run hello.cpp
echo ==========================================================
pause
exit /b 0

:fail
echo.
echo [ERROR] build failed - see the compiler messages above.
echo You can retry manually, e.g.:  build.bat -c "gcc -O2"
pause
exit /b 1

:do_clean
call build-t++.bat -clean
del /q "%~dp0t++.exe" "%~dp0libtc++.dll" 2>nul
echo Clean done.
pause
exit /b 0
