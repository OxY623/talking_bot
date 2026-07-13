@echo off
chcp 65001 >nul 2>&1
title Переводчик - Запуск

echo ========================================
echo Переводчик - Автоматический запуск
echo ========================================
echo.

REM Получаем путь к директории скрипта
set "SCRIPT_DIR=%~dp0"
cd /d "%SCRIPT_DIR%"

echo [1/4] Проверка виртуального окружения...
if not exist ".venv" (
    echo [INFO] Виртуальное окружение не найдено. Создание...
    python -m venv .venv
    if errorlevel 1 (
        echo [ОШИБКА] Не удалось создать виртуальное окружение!
        echo Убедитесь, что Python установлен и добавлен в PATH
        pause
        exit /b 1
    )
    echo [OK] Виртуальное окружение создано
) else (
    echo [OK] Виртуальное окружение найдено
)

echo.
echo [2/4] Активация виртуального окружения...
REM Используем activate.bat для bat-файлов (Activate.ps1 для PowerShell)
if exist ".venv\Scripts\activate.bat" (
    call .venv\Scripts\activate.bat
) else (
    echo [ОШИБКА] Файл активации не найден!
    pause
    exit /b 1
)
if errorlevel 1 (
    echo [ОШИБКА] Не удалось активировать виртуальное окружение!
    pause
    exit /b 1
)
echo [OK] Виртуальное окружение активировано

echo.
echo [3/4] Проверка зависимостей...
if not exist ".venv\Scripts\pip.exe" (
    echo [INFO] pip не найден, обновление виртуального окружения...
    python -m ensurepip --upgrade
)

REM Проверяем наличие основных библиотек
python -c "import tkinter" 2>nul
if errorlevel 1 (
    echo [INFO] Установка зависимостей...
    pip install -r requirements.txt --quiet
    if errorlevel 1 (
        echo [ПРЕДУПРЕЖДЕНИЕ] Некоторые зависимости могут быть не установлены
    ) else (
        echo [OK] Зависимости установлены
    )
) else (
    echo [OK] Основные зависимости найдены
)

echo.
echo [4/4] Запуск приложения...
echo ========================================
echo.

REM Запускаем приложение напрямую из исходного кода
if exist "translator_app.py" (
    echo [INFO] Запуск приложения из исходного кода...
    python translator_app.py
) else (
    echo [ОШИБКА] Файл translator_app.py не найден!
    echo Убедитесь, что файл находится в текущей директории.
    pause
    exit /b 1
)

echo.
echo [OK] Приложение запущено!
echo Окно приложения должно открыться.
echo.
timeout /t 2 >nul

