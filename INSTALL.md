# Установка

## Требования

- Python 3.6 или выше
- pip (обычно идет с Python)

## Быстрая установка

### 1. Клонировать репозиторий

```bash
git clone https://github.com/username/file-dates-tools.git
cd file-dates-tools
```

### 2. Установить зависимости

```bash
pip install -r requirements.txt
```

Или для конкретного пользователя:

```bash
pip install --user -r requirements.txt
```

## Зависимости

### Обязательные

Нет! Скрипты работают только с стандартной библиотекой Python.

### Опциональные

**Для работы с EXIF** (рекомендуется):

```bash
pip install Pillow
```

Без Pillow скрипт `set_file_dates.py` будет работать только с именами файлов, но не сможет читать EXIF.

**Для Windows** (установка времени создания):

```bash
pip install pywin32
```

Без pywin32 на Windows будет установлено только время модификации.

## Проверка установки

```bash
# Проверить версию Python
python3 --version

# Проверить Pillow (опционально)
python3 -c "from PIL import Image; print('Pillow OK')"

# Запустить тестовый скрипт
python3 tests/create_google_takeout_test.py
python3 src/google_takeout_dates.py test_google_takeout
```

Если все команды выполнились без ошибок - установка прошла успешно!

## Использование без установки

Скрипты можно запускать напрямую:

```bash
python3 src/google_takeout_dates.py /path/to/directory
python3 src/set_file_dates.py /path/to/directory
python3 src/process_all_dates.py /path/to/directory
```

## Обновление

```bash
git pull origin main
pip install -r requirements.txt --upgrade
```

## Удаление

Просто удалите директорию проекта:

```bash
cd ..
rm -rf file-dates-tools
```

Если устанавливали Pillow:

```bash
pip uninstall Pillow pywin32
```

## Решение проблем

### Python не найден

**Linux/Mac:**
```bash
sudo apt install python3 python3-pip   # Debian/Ubuntu
sudo yum install python3 python3-pip   # RedHat/CentOS
brew install python3                    # macOS
```

**Windows:**

Скачайте с https://www.python.org/downloads/

### pip не найден

```bash
python3 -m ensurepip --upgrade
```

### Ошибка прав доступа

Используйте `--user`:

```bash
pip install --user -r requirements.txt
```

Или виртуальное окружение:

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

## Следующие шаги

После установки читайте:

- [README.md](README.md) - общий обзор
- [docs/GOOGLE_TAKEOUT_README.md](docs/GOOGLE_TAKEOUT_README.md) - Google Takeout
- [docs/SET_FILE_DATES_README.md](docs/SET_FILE_DATES_README.md) - EXIF + имена файлов

