@echo off
echo ========================================
echo Пересборка приложения с исправленным numpy
echo ========================================
echo.

echo Шаг 1: Обновление setuptools и pip...
pip install --upgrade pip setuptools wheel

echo.
echo Шаг 2: Удаление старой версии numpy...
pip uninstall numpy -y

echo.
echo Шаг 3: Установка совместимой версии numpy (используя wheel)...
pip install --only-binary :all: numpy==1.24.3

echo.
echo Шаг 3: Очистка предыдущей сборки...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

echo.
echo Шаг 4: Запуск сборки...
pyinstaller translator_app.spec --clean

echo.
if exist dist\TranslatorApp.exe (
    echo ========================================
    echo Сборка завершена успешно!
    echo Исполняемый файл: dist\TranslatorApp.exe
    echo ========================================
) else (
    echo ========================================
    echo Ошибка сборки!
    echo ========================================
)

echo.
pause

