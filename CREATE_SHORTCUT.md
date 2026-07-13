# Создание ярлыка на рабочем столе

## Способ 1: Через проводник Windows (простой)

1. Найдите файл `start_translator.bat` в папке проекта
2. Щелкните правой кнопкой мыши → **Создать ярлык**
3. Переместите ярлык на рабочий стол
4. (Опционально) Щелкните правой кнопкой на ярлыке → **Свойства** → измените значок

## Способ 2: Через PowerShell (автоматический)

Запустите PowerShell от имени администратора и выполните:

```powershell
# Путь к вашему проекту
$ProjectPath = "G:\final_work\talking_bot"
$DesktopPath = [Environment]::GetFolderPath("Desktop")
$ShortcutPath = Join-Path $DesktopPath "Переводчик.lnk"

# Создание ярлыка
$WshShell = New-Object -ComObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut($ShortcutPath)
$Shortcut.TargetPath = Join-Path $ProjectPath "start_translator.bat"
$Shortcut.WorkingDirectory = $ProjectPath
$Shortcut.Description = "Запуск переводчика"
$Shortcut.Save()

Write-Host "Ярлык создан: $ShortcutPath"
```

## Способ 3: Через VBScript

Создайте файл `create_shortcut.vbs`:

```vbscript
Set oWS = WScript.CreateObject("WScript.Shell")
sLinkFile = oWS.SpecialFolders("Desktop") & "\Переводчик.lnk"
Set oLink = oWS.CreateShortcut(sLinkFile)
oLink.TargetPath = "G:\final_work\talking_bot\start_translator.bat"
oLink.WorkingDirectory = "G:\final_work\talking_bot"
oLink.Description = "Запуск переводчика"
oLink.Save
```

Запустите этот файл двойным кликом.

## Использование

После создания ярлыка просто дважды кликните на него:
- Скрипт автоматически создаст виртуальное окружение (если его нет)
- Активирует его
- Установит зависимости (если нужно)
- Запустит приложение **напрямую из исходного кода Python** (`translator_app.py`)

**Примечание:** Скрипт запускает приложение из исходного кода, а не из собранного exe файла. Это гарантирует стабильную работу приложения.

## Примечания

- **start_translator.bat** - использует cmd (работает везде)
- **start_translator_ps1.ps1** - использует PowerShell (требует разрешения на выполнение скриптов)

Если PowerShell блокирует выполнение, выполните в PowerShell:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

