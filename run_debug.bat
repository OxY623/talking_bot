@echo off
echo Запуск приложения с отладкой...
echo.

if exist dist\TranslatorApp.exe (
    echo Запуск TranslatorApp.exe...
    echo.
    echo Если окно закроется сразу, ошибка будет видна ниже:
    echo ========================================
    echo.
    dist\TranslatorApp.exe
    echo.
    echo ========================================
    echo Приложение завершило работу.
) else (
    echo Файл TranslatorApp.exe не найден в папке dist!
    echo Запуск в режиме разработки...
    python translator_app.py
)

echo.
pause

