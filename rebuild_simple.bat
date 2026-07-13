@echo off
echo ========================================
echo Пересборка приложения (упрощенная версия)
echo ========================================
echo.

echo Обновление setuptools...
pip install --upgrade setuptools wheel

echo.
echo Установка numpy 1.26.4 (совместим с Python 3.12 и PyInstaller)...
pip install numpy==1.26.4

echo.
echo Очистка предыдущей сборки...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

echo.
echo Запуск сборки...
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

