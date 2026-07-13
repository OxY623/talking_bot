@echo off
echo Запуск приложения Переводчик...
echo.

if exist dist\TranslatorApp.exe (
    echo Запуск собранного приложения...
    echo Если окно сразу закрывается, используйте run_debug.bat для просмотра ошибки
    echo.
    dist\TranslatorApp.exe
    if errorlevel 1 (
        echo.
        echo Произошла ошибка! Используйте run_debug.bat для просмотра деталей.
        pause
    )
) else (
    echo Исполняемый файл не найден!
    echo Запуск в режиме разработки...
    python translator_app.py
    pause
)

