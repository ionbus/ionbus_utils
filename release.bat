@echo off
setlocal
cd /d "%~dp0" || exit /b 1
where python >nul 2>nul || (
    echo Activate a Python environment 1>&2
    exit /b 1
)
if "%~1"=="" (
    python -m ionbus_build release build-pip
) else (
    python -m ionbus_build release %*
)
exit /b %errorlevel%
