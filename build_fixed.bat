@echo off
echo Сборка приложения переводчика (исправленная версия)...
echo.

REM Проверка установки pyinstaller
python -c "import pyinstaller" 2>nul
if errorlevel 1 (
    echo Установка PyInstaller...
    pip install pyinstaller
)

echo.
echo Установка недостающих зависимостей...
pip install jaraco.text more-itertools setuptools

echo.
echo Запуск сборки...
pyinstaller translator_app.spec --clean

echo.
if exist dist\TranslatorApp.exe (
    echo Сборка завершена успешно!
    echo Исполняемый файл находится в папке dist\TranslatorApp.exe
) else (
    echo Ошибка сборки! Проверьте сообщения выше.
)
pause

