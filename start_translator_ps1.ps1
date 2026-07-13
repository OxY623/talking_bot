# Скрипт запуска переводчика с виртуальным окружением
# Кодировка UTF-8
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Переводчик - Автоматический запуск" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Получаем путь к директории скрипта
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ScriptDir

Write-Host "[1/4] Проверка виртуального окружения..." -ForegroundColor Yellow
if (-not (Test-Path ".venv")) {
    Write-Host "[INFO] Виртуальное окружение не найдено. Создание..." -ForegroundColor Yellow
    python -m venv .venv
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[ОШИБКА] Не удалось создать виртуальное окружение!" -ForegroundColor Red
        Write-Host "Убедитесь, что Python установлен и добавлен в PATH" -ForegroundColor Red
        Read-Host "Нажмите Enter для выхода"
        exit 1
    }
    Write-Host "[OK] Виртуальное окружение создано" -ForegroundColor Green
} else {
    Write-Host "[OK] Виртуальное окружение найдено" -ForegroundColor Green
}

Write-Host ""
Write-Host "[2/4] Активация виртуального окружения..." -ForegroundColor Yellow
& ".venv\Scripts\Activate.ps1"
if ($LASTEXITCODE -ne 0) {
    Write-Host "[ОШИБКА] Не удалось активировать виртуальное окружение!" -ForegroundColor Red
    Read-Host "Нажмите Enter для выхода"
    exit 1
}
Write-Host "[OK] Виртуальное окружение активировано" -ForegroundColor Green

Write-Host ""
Write-Host "[3/4] Проверка зависимостей..." -ForegroundColor Yellow
try {
    python -c "import tkinter" 2>$null
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[INFO] Установка зависимостей..." -ForegroundColor Yellow
        pip install -r requirements.txt --quiet
        if ($LASTEXITCODE -eq 0) {
            Write-Host "[OK] Зависимости установлены" -ForegroundColor Green
        } else {
            Write-Host "[ПРЕДУПРЕЖДЕНИЕ] Некоторые зависимости могут быть не установлены" -ForegroundColor Yellow
        }
    } else {
        Write-Host "[OK] Основные зависимости найдены" -ForegroundColor Green
    }
} catch {
    Write-Host "[ПРЕДУПРЕЖДЕНИЕ] Ошибка при проверке зависимостей" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "[4/4] Запуск приложения..." -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Запускаем приложение напрямую из исходного кода
if (Test-Path "translator_app.py") {
    Write-Host "[INFO] Запуск приложения из исходного кода..." -ForegroundColor Cyan
    python translator_app.py
} else {
    Write-Host "[ОШИБКА] Файл translator_app.py не найден!" -ForegroundColor Red
    Write-Host "Убедитесь, что файл находится в текущей директории." -ForegroundColor Red
    Read-Host "Нажмите Enter для выхода"
    exit 1
}

Write-Host ""
Write-Host "[OK] Приложение запущено!" -ForegroundColor Green
Write-Host "Окно приложения должно открыться." -ForegroundColor Green
Start-Sleep -Seconds 2

