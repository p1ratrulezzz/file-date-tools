# Примеры использования

## Быстрый старт

### Google Takeout

```bash
# После экспорта Google Photos
python3 src/google_takeout_dates.py ~/Downloads/Takeout/Google\ Photos
```

### Обычные фотографии

```bash
# Фотографии с камеры
python3 src/set_file_dates.py ~/Pictures/Camera
```

### Все сразу

```bash
# Максимальное покрытие
python3 src/process_all_dates.py ~/Pictures
```

## Детальные примеры

### 1. Восстановление дат из Google Takeout

```bash
# Шаг 1: Распаковать архив
cd ~/Downloads
unzip takeout-20230101.zip

# Шаг 2: Обработать метаданные
cd ~/file-dates-tools
python3 src/google_takeout_dates.py ~/Downloads/Takeout/Google\ Photos

# Результат: все фото и видео получат даты из JSON метаданных
```

### 2. Обработка фотографий с EXIF

```bash
# Фотографии с камеры обычно имеют EXIF
python3 src/set_file_dates.py /media/camera/DCIM

# Результат: даты из EXIF метаданных
```

### 3. Файлы с датами в именах

```bash
# Если фото названы как: 2021-09-20 15-30-45.jpg
python3 src/set_file_dates.py ~/renamed_photos

# Результат: даты из имен файлов
```

### 4. Смешанный архив

```bash
# Архив с разными типами файлов:
# - Часть из Google Takeout (с JSON)
# - Часть с EXIF
# - Часть с датами в именах

python3 src/process_all_dates.py ~/mixed_photo_archive

# Результат: обработаны все возможные файлы
```

## Специальные случаи

### Только одна поддиректория

```bash
# Обработать только конкретную папку
python3 src/google_takeout_dates.py "~/Takeout/Google Photos/2021"
```

### Проверка перед обработкой

```bash
# Сначала проверить, есть ли EXIF
python3 tests/test_exif.py ~/Pictures

# Потом обработать
python3 src/set_file_dates.py ~/Pictures
```

### Обработка с логами

```bash
# Запустить и сохранить вывод в файл
python3 src/google_takeout_dates.py ~/Takeout 2>&1 | tee processing.log

# Проверить пропущенные файлы
cat google_takeout_processing.log
```

## Workflow для Google Takeout

### Полный цикл

```bash
# 1. Скачать экспорт с Google Photos
# (через takeout.google.com)

# 2. Распаковать
cd ~/Downloads
unzip takeout-20230101.zip

# 3. Обработать метаданные Google
cd ~/file-dates-tools
python3 src/google_takeout_dates.py ~/Downloads/Takeout/Google\ Photos

# 4. Обработать оставшиеся файлы
python3 src/set_file_dates.py ~/Downloads/Takeout/Google\ Photos

# 5. Проверить логи
ls -l ~/Downloads/Takeout/Google\ Photos/*.log

# 6. Переместить в постоянное хранилище
mv ~/Downloads/Takeout/Google\ Photos/* ~/Pictures/Archive/
```

## Тестирование перед реальным использованием

```bash
# Создать тестовые данные
python3 tests/create_google_takeout_test.py
python3 tests/create_test_files.py

# Протестировать скрипты
python3 src/google_takeout_dates.py test_google_takeout
python3 src/set_file_dates.py test_photos

# Проверить результаты
ls -l --time-style=long-iso test_google_takeout/
ls -l --time-style=long-iso test_photos/

# Удалить тестовые данные
rm -rf test_google_takeout test_photos
```

## Полезные команды

### Проверка результатов

```bash
# Посмотреть даты файлов
ls -l --time-style=long-iso /path/to/photos/

# Найти файлы без измененных дат (текущая дата)
find /path/to/photos -mtime -1

# Найти все обработанные файлы за конкретную дату
find /path/to/photos -newermt "2021-01-01" ! -newermt "2021-12-31"
```

### Статистика

```bash
# Подсчитать обработанные файлы
grep "ОБРАБОТАН" google_takeout_processing.log | wc -l

# Подсчитать пропущенные
grep "ПРОПУЩЕН" google_takeout_processing.log | wc -l
```

## Интеграция с другими инструментами

### С rsync

```bash
# Обработать даты перед синхронизацией
python3 src/process_all_dates.py ~/Pictures/Import
rsync -av --update ~/Pictures/Import/ ~/Pictures/Archive/
```

### С exiftool

```bash
# Сначала наш скрипт (быстрый)
python3 src/set_file_dates.py ~/Photos

# Затем exiftool только для файлов без EXIF
find ~/Photos -name "*.jpg" -exec python3 tests/test_exif.py {} \; 2>&1 | grep "Нет EXIF"
```

## Помощь

Для подробной информации смотрите:

- [README.md](README.md) - общее описание
- [docs/GOOGLE_TAKEOUT_README.md](docs/GOOGLE_TAKEOUT_README.md) - Google Takeout
- [docs/SET_FILE_DATES_README.md](docs/SET_FILE_DATES_README.md) - EXIF + имена
- [INSTALL.md](INSTALL.md) - установка

