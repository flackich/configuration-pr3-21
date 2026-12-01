@echo off
cd /d "%~dp0"
if "%~1"=="assembler" goto assembler
if "%~1"=="interpreter" goto interpreter
echo Use: run.bat assembler or run.bat interpreter with options
exit /b 2
:assembler
py -3 -m src.assembler %2 %3 %4 %5 %6 %7 %8 %9
exit /b %errorlevel%
:interpreter
py -3 -m src.interpreter %2 %3 %4 %5 %6 %7 %8 %9
exit /b %errorlevel%
