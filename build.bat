@echo off
echo Сборка приложения переводчика...
echo.

REM Проверка установки pyinstaller
python -c "import pyinstaller" 2>nul
if errorlevel 1 (
    echo Установка PyInstaller...
    pip install pyinstaller
)

echo.
echo Установка/обновление зависимостей...
pip install --upgrade setuptools wheel
pip install numpy==1.26.4 jaraco.text more-itertools

echo.
echo Запуск сборки...
pyinstaller translator_app.spec --clean

echo.
echo Сборка завершена!
echo Исполняемый файл находится в папке dist\TranslatorApp.exe
pause

