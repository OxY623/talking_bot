# Быстрое решение проблемы с numpy

## Проблема
Ошибка при установке numpy 1.24.3 из-за несовместимости с Python 3.12.

## Решение

### Вариант 1: Использовать упрощенную пересборку (РЕКОМЕНДУЕТСЯ)

```bash
rebuild_simple.bat
```

Этот скрипт:
- Обновит setuptools до совместимой версии
- Установит numpy 1.26.4 (совместим с Python 3.12)
- Пересоберет приложение

### Вариант 2: Ручная установка

```bash
pip install --upgrade setuptools wheel
pip install numpy==1.26.4
pyinstaller translator_app.spec --clean
```

### Вариант 3: Если все еще не работает

Попробуйте использовать numpy из предкомпилированных wheel:

```bash
pip install --upgrade pip setuptools wheel
pip install --only-binary :all: numpy==1.26.4
pyinstaller translator_app.spec --clean
```

## После успешной сборки

Запустите приложение:
```bash
dist\TranslatorApp.exe
```

Или используйте:
```bash
run_debug.bat
```

