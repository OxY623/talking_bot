@echo off
chcp 65001 >nul
echo ========================================
echo Тестирование TranslatorApp.exe
echo ========================================
echo.

if not exist dist\TranslatorApp.exe (
    echo ОШИБКА: Файл dist\TranslatorApp.exe не найден!
    echo Выполните сборку: rebuild_simple.bat
    pause
    exit /b 1
)

echo Запуск приложения...
echo Если приложение закроется, ошибка будет показана ниже:
echo ========================================
echo.

cd dist
TranslatorApp.exe
set EXIT_CODE=%ERRORLEVEL%
cd ..

echo.
echo ========================================
if %EXIT_CODE% EQU 0 (
    echo Приложение завершилось нормально (код: %EXIT_CODE%)
) else (
    echo Приложение завершилось с ошибкой (код: %EXIT_CODE%)
)
echo ========================================
echo.

pause

