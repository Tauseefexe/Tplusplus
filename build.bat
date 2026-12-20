@echo off
REM ==============================================================
REM  T++ - The Tiny C++ Compiler : Windows build
REM  Double-click this file to build t++.exe (needs MinGW gcc).
REM
REM  Requirements: gcc from MinGW / MSYS2 / TDM-GCC on your PATH
REM    (download MSYS2 from https://msys2.org if you have no gcc)
REM
REM  T++ modifications Copyright (c) 2026 Tauseef Ahmad Umar
REM  Based on TCC by Fabrice Bellard (LGPL v2.1)
REM ==============================================================

where gcc >nul 2>nul
if errorlevel 1 (
    echo [ERROR] gcc not found. Install MSYS2 / MinGW and add it to PATH.
    pause
    exit /b 1
)

cd /d "%~dp0win32"
echo Building T++ with gcc ...
call build-tcc.bat
if errorlevel 1 (
    echo.
    echo [ERROR] build failed - see messages above.
    pause
    exit /b 1
)

if exist tcc.exe copy /Y tcc.exe "%~dp0t++.exe" >nul
if not exist "%~dp0t++.exe" (
    echo [ERROR] tcc.exe was not produced.
    pause
    exit /b 1
)

echo.
echo SUCCESS! Built:  %~dp0t++.exe
echo Try it:   t++.exe -run hello.cpp
pause
