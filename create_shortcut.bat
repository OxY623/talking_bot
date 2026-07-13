@echo off
chcp 65001 >nul 2>&1
echo Создание ярлыка на рабочем столе...
echo.

REM Получаем путь к рабочему столу
for /f "tokens=3*" %%a in ('reg query "HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders" /v Desktop 2^>nul') do set "DESKTOP=%%b"

if "%DESKTOP%"=="" (
    echo Ошибка: не удалось найти путь к рабочему столу
    set "DESKTOP=%USERPROFILE%\Desktop"
)

REM Получаем путь к текущей директории
set "CURRENT_DIR=%~dp0"
set "CURRENT_DIR=%CURRENT_DIR:~0,-1%"

REM Создаем VBS скрипт для создания ярлыка
set "VBS_FILE=%TEMP%\create_shortcut_temp.vbs"
(
echo Set oWS = WScript.CreateObject^("WScript.Shell"^)
echo sLinkFile = oWS.SpecialFolders^("Desktop"^) ^& "\Переводчик.lnk"
echo Set oLink = oWS.CreateShortcut^(sLinkFile^)
echo oLink.TargetPath = "%CURRENT_DIR%\start_translator.bat"
echo oLink.WorkingDirectory = "%CURRENT_DIR%"
echo oLink.Description = "Запуск переводчика"
echo oLink.IconLocation = "%CURRENT_DIR%\start_translator.bat,0"
echo oLink.Save
) > "%VBS_FILE%"

REM Запускаем VBS скрипт
cscript //nologo "%VBS_FILE%"

REM Удаляем временный файл
del "%VBS_FILE%" >nul 2>&1

if exist "%DESKTOP%\Переводчик.lnk" (
    echo [OK] Ярлык успешно создан на рабочем столе!
    echo Файл: %DESKTOP%\Переводчик.lnk
) else (
    echo [ОШИБКА] Не удалось создать ярлык
)

echo.
pause

