@echo off
rem Install OperationPostern into the Hearts of Iron IV user mod folder.
rem Usage: tools\install.bat [destination-mod-folder]
setlocal

set "ROOT_DIR=%~dp0.."
if not "%~1"=="" (
    set "DEST=%~1"
) else (
    set "DEST=%USERPROFILE%\Documents\Paradox Interactive\Hearts of Iron IV\mod"
)

if not exist "%ROOT_DIR%\OperationPostern" (
    echo ERROR: OperationPostern\ folder not found next to tools\ ^(run from the unpacked delivery root^).
    exit /b 1
)

if not exist "%DEST%" mkdir "%DEST%"
if exist "%DEST%\OperationPostern" rmdir /s /q "%DEST%\OperationPostern"
xcopy /e /i /y "%ROOT_DIR%\OperationPostern" "%DEST%\OperationPostern\" >nul
if exist "%ROOT_DIR%\OperationPostern.mod" copy /y "%ROOT_DIR%\OperationPostern.mod" "%DEST%\OperationPostern.mod" >nul

echo Installed:
echo   %DEST%\OperationPostern\
echo   %DEST%\OperationPostern.mod
echo Enable 'Operation Postern' in the Hearts of Iron IV launcher, then start a 1936 game.
endlocal
