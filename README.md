# Инструменты для установки дат файлов

Набор Python скриптов для автоматической установки дат создания и изменения файлов из различных источников метаданных.

## 📦 Содержание

### Основные скрипты (`src/`)

1. **`google_takeout_dates.py`** - Обработка Google Takeout метаданных (JSON)
2. **`set_file_dates.py`** - Обработка EXIF + имена файлов  
3. **`process_all_dates.py`** - Комбинированная обработка (все методы)

### Вспомогательные скрипты (`tests/`)

- `test_exif.py` - Проверка EXIF метаданных в фотографиях
- `create_google_takeout_test.py` - Создание тестовой структуры Google Takeout
- `create_truncated_test.py` - Тест обрезанных имен файлов
- `create_test_files.py` - Создание тестовых файлов для общих тестов

### Документация (`docs/`)

- `GOOGLE_TAKEOUT_README.md` - Детальное описание Google Takeout скрипта
- `SET_FILE_DATES_README.md` - Детальное описание EXIF + имена файлов

## 🚀 Быстрый старт

### Установка зависимостей

```bash
# Для работы с EXIF (рекомендуется)
pip3 install Pillow

# Или все зависимости сразу
pip3 install -r set_file_dates_requirements.txt
```

### Обработка Google Takeout

```bash
# Обработать только Google Takeout метаданные (JSON)
python3 src/google_takeout_dates.py /path/to/google_takeout
```

### Обработка фотографий (EXIF + имена)

```bash
# Обработать через EXIF и имена файлов
python3 src/set_file_dates.py /path/to/photos
```

### Максимальное покрытие

```bash
# Использовать все методы подряд (Google Takeout → EXIF → имена)
python3 src/process_all_dates.py /path/to/directory
```

## 📋 Сравнение скриптов

| Скрипт | Источник даты | Когда использовать |
|--------|--------------|-------------------|
| **google_takeout_dates.py** | JSON метаданные Google Takeout | После экспорта Google Photos |
| **set_file_dates.py** | EXIF + имена файлов | Обычные фотографии с EXIF |
| **process_all_dates.py** | Все вместе | Максимальное покрытие |

## 🎯 Сценарии использования

### 1. Обработка экспорта Google Takeout

```bash
# Распаковать архив
unzip takeout-20230101.zip

# Обработать метаданные Google
python3 src/google_takeout_dates.py Takeout/Google\ Photos

# Обработать оставшиеся файлы
python3 src/set_file_dates.py Takeout/Google\ Photos
```

### 2. Обработка фотографий с камеры

```bash
# Только EXIF и имена файлов
python3 src/set_file_dates.py /media/camera/DCIM
```

### 3. Обработка смешанного архива

```bash
# Все методы сразу
python3 src/process_all_dates.py ~/Photos
```

## 📖 Подробная документация

- [docs/GOOGLE_TAKEOUT_README.md](docs/GOOGLE_TAKEOUT_README.md) - Google Takeout скрипт
- [docs/SET_FILE_DATES_README.md](docs/SET_FILE_DATES_README.md) - EXIF + имена файлов

## ⚙️ Особенности

### google_takeout_dates.py

✅ **Умное сопоставление файлов**
- Работает с обрезанными именами
- Автоматически находит соответствующие медиафайлы
- Пример: `Screen_Recording...Explo.json` → `Screen_Recording...Explor.mp4`

✅ **Приоритет дат**
1. photoTakenTime (дата съемки)
2. creationTime (дата создания)
3. photoLastModifiedTime (дата изменения)

### set_file_dates.py

✅ **Множественные источники**
1. EXIF метаданные (приоритет)
2. Имя файла (резерв)

✅ **Поддержка форматов имен**
- `2017-12-09 23-38-15.JPG` (дефисы)
- `2012-12-12 17.41.59.jpg` (точки)
- `2013-02-18 22.07.09-1.jpg` (с суффиксом)

### process_all_dates.py

✅ **Последовательная обработка**
1. Google Takeout JSON
2. EXIF метаданные
3. Имена файлов

✅ **Максимальное покрытие**
- Обрабатывает максимум файлов
- Детальная статистика
- Два лог-файла

## 🛠 Решение проблем

### Google Takeout: Медиафайл не найден

**Причина**: Имена JSON и медиафайла не совпадают (обрезаны)

**Решение**: Скрипт автоматически ищет по префиксу (исправлено!)

### EXIF: Не найдены метаданные

**Причина**: Библиотека Pillow не установлена

**Решение**:
```bash
pip3 install Pillow
```

### Имя файла: Неподходящий формат

**Причина**: Имя файла не содержит дату в формате `YYYY-MM-DD HH-MM-SS`

**Решение**: Используйте Google Takeout метаданные или переименуйте файлы

## 📊 Примеры вывода

### google_takeout_dates.py
```
Обработка Google Takeout метаданных в директории: ~/Takeout
Режим: РЕКУРСИВНЫЙ
--------------------------------------------------------------------------------
ОБРАБОТАН: IMG_1234.jpg -> taken: 2021-09-28 13:56:23, modified: 2022-02-21 08:39:10
ОБРАБОТАН: Screen_Recording...Explor.mp4 -> taken: 2021-11-14 16:43:47
--------------------------------------------------------------------------------
Найдено JSON файлов: 150
Обработано медиафайлов: 148
```

### set_file_dates.py
```
Обработка файлов в директории: ~/Photos
Режим: РЕКУРСИВНЫЙ (включая все поддиректории)
EXIF: поддержка включена (будет использована в приоритете)
--------------------------------------------------------------------------------
ОБРАБОТАН [EXIF    ]: DSC_1234.jpg -> 2020-06-20 08:45:30
ОБРАБОТАН [filename]: 2019-03-25 14-22-10.jpg -> 2019-03-25 14:22:10
--------------------------------------------------------------------------------
Обработано файлов: 2
  - из EXIF: 1
  - из имени файла: 1
```

## 🔧 Тестирование

### Создать тестовые данные

```bash
# Google Takeout структура
python3 tests/create_google_takeout_test.py

# Тест обрезанных имен
python3 tests/create_truncated_test.py

# Общие тесты
python3 tests/create_test_files.py
```

### Проверить EXIF

```bash
# Проверить EXIF в фото
python3 tests/test_exif.py photo.jpg

# Проверить директорию
python3 tests/test_exif.py /path/to/photos
```

## 📝 Примечания

- Все скрипты безопасны - не удаляют и не перемещают файлы
- Системные файлы (._*, Thumbs.db) игнорируются автоматически
- На Linux время создания может не поддерживаться файловой системой
- Для Windows рекомендуется установить `pywin32` для установки времени создания
- Рекурсивная обработка включена по умолчанию

## 🎉 Рекомендуемый порядок использования

Для максимального покрытия:

1. **Google Takeout** → `src/google_takeout_dates.py`
2. **EXIF + имена** → `src/set_file_dates.py`

Или просто:

```bash
python3 src/process_all_dates.py ~/Photos
```

Это обработает все файлы из всех доступных источников!

## 📄 Лицензия

MIT License - см. [LICENSE](LICENSE)

## 🤝 Вклад

Создано для решения проблемы восстановления дат файлов из различных источников метаданных (Google Takeout, EXIF, имена файлов).

Contributions are welcome!

