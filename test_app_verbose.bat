@echo off
chcp 65001 >nul 2>&1
cls
echo ========================================
echo Детальное тестирование TranslatorApp.exe
echo ========================================
echo.

if not exist dist\TranslatorApp.exe (
    echo [ОШИБКА] Файл dist\TranslatorApp.exe не найден!
    echo Выполните сборку: rebuild_simple.bat
    echo.
    pause
    exit /b 1
)

echo [INFO] Файл найден: dist\TranslatorApp.exe
echo [INFO] Размер файла:
dir dist\TranslatorApp.exe | find "TranslatorApp.exe"
echo.
echo [INFO] Запуск приложения...
echo [INFO] Консоль будет открыта для просмотра ошибок
echo ========================================
echo.

cd dist
call TranslatorApp.exe
set EXIT_CODE=%ERRORLEVEL%
cd ..

echo.
echo ========================================
echo [RESULT] Код завершения: %EXIT_CODE%
if %EXIT_CODE% EQU 0 (
    echo [OK] Приложение завершилось нормально
) else (
    echo [ERROR] Приложение завершилось с ошибкой
    echo Проверьте сообщения об ошибках выше
)
echo ========================================
echo.
echo Нажмите любую клавишу для выхода...
pause >nul

