#!/usr/bin/env python3
"""
Скрипт для установки даты создания и изменения файлов на основе их имени или EXIF метаданных.
Формат имени файла: "2017-12-09 23-38-15.JPG" или "2017-12-09 23.38.15.JPG"
"""

import os
import re
import sys
from datetime import datetime
from pathlib import Path

# Для работы с EXIF метаданными
try:
    from PIL import Image
    from PIL.ExifTags import TAGS
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

# Для установки времени создания в Windows
try:
    import win32file
    import win32con
    import pywintypes
    HAS_WIN32 = True
except ImportError:
    HAS_WIN32 = False


def parse_datetime_from_filename(filename):
    """
    Извлекает дату и время из имени файла.
    Ожидаемые форматы:
    - "2017-12-09 23-38-15.JPG"
    - "2017-12-09 23.38.15.JPG"
    - "2017-12-09 23-38-15-1.JPG" (с суффиксом)

    Returns:
        datetime object или None если формат не подходит
    """
    # Берем ровно первые 19 символов для даты (YYYY-MM-DD HH:MM:SS)
    # Паттерн поддерживает как дефисы, так и точки в качестве разделителей времени
    pattern = r'^(\d{4})-(\d{2})-(\d{2})\s+(\d{2})[-.](\d{2})[-.](\d{2})'

    match = re.match(pattern, filename)
    if not match:
        return None

    try:
        year, month, day, hour, minute, second = map(int, match.groups())
        dt = datetime(year, month, day, hour, minute, second)
        return dt
    except ValueError:
        return None


def get_exif_datetime(filepath):
    """
    Извлекает дату и время из EXIF метаданных фотографии.

    Args:
        filepath: путь к файлу изображения

    Returns:
        datetime object или None если EXIF недоступен или дата не найдена
    """
    if not HAS_PIL:
        return None

    try:
        image = Image.open(filepath)
        exif_data = image._getexif()

        if exif_data is None:
            return None

        # Ищем теги с датой/временем
        # 36867 = DateTimeOriginal (дата съемки)
        # 36868 = DateTimeDigitized (дата оцифровки)
        # 306 = DateTime (дата изменения)
        date_tags = [36867, 36868, 306]

        for tag_id in date_tags:
            if tag_id in exif_data:
                date_str = exif_data[tag_id]
                # EXIF формат: "2017:12:09 23:38:15"
                try:
                    dt = datetime.strptime(date_str, '%Y:%m:%d %H:%M:%S')
                    return dt
                except (ValueError, TypeError):
                    continue

        return None
    except (IOError, OSError, AttributeError, KeyError):
        return None


def set_file_times(filepath, dt):
    """
    Устанавливает время создания и изменения файла.

    Args:
        filepath: путь к файлу
        dt: datetime объект с нужной датой
    """
    timestamp = dt.timestamp()

    # Установка времени доступа и модификации (работает на всех ОС)
    os.utime(filepath, (timestamp, timestamp))

    # Установка времени создания (только для Windows)
    if HAS_WIN32 and sys.platform == 'win32':
        try:
            wintime = pywintypes.Time(timestamp)
            winfile = win32file.CreateFile(
                filepath,
                win32con.GENERIC_WRITE,
                win32con.FILE_SHARE_READ | win32con.FILE_SHARE_WRITE | win32con.FILE_SHARE_DELETE,
                None,
                win32con.OPEN_EXISTING,
                win32con.FILE_ATTRIBUTE_NORMAL,
                None
            )
            win32file.SetFileTime(winfile, wintime, wintime, wintime)
            winfile.close()
        except Exception as e:
            print(f"Предупреждение: не удалось установить время создания для {filepath}: {e}")


def is_system_file(filename):
    """
    Проверяет, является ли файл служебным/системным.

    Args:
        filename: имя файла

    Returns:
        True если файл системный и его нужно пропустить
    """
    # macOS AppleDouble файлы
    if filename.startswith('._'):
        return True
    # Windows Thumbs.db
    if filename.lower() in ['thumbs.db', 'desktop.ini']:
        return True
    # Linux скрытые файлы (опционально - можно закомментировать)
    # if filename.startswith('.'):
    #     return True
    return False


def process_directory(directory_path, log_file='skipped_files.log', recursive=True):
    """
    Обрабатывает все файлы в директории (рекурсивно или нет).

    Args:
        directory_path: путь к директории
        log_file: файл для записи пропущенных файлов
        recursive: обрабатывать поддиректории рекурсивно
    """
    directory = Path(directory_path)

    if not directory.exists() or not directory.is_dir():
        print(f"Ошибка: {directory_path} не является директорией")
        return

    processed = 0
    skipped = 0
    skipped_files = []
    system_files_count = 0
    from_exif_count = 0
    from_filename_count = 0

    print(f"Обработка файлов в директории: {directory_path}")
    if recursive:
        print("Режим: РЕКУРСИВНЫЙ (включая все поддиректории)")
    else:
        print("Режим: только файлы в корневой директории")
    if HAS_PIL:
        print("EXIF: поддержка включена (будет использована в приоритете)")
    else:
        print("EXIF: не поддерживается (установите Pillow: pip install Pillow)")
    print("-" * 80)

    # Используем rglob для рекурсивного обхода или glob для обычного
    file_iterator = directory.rglob('*') if recursive else directory.glob('*')

    for file_path in file_iterator:
        if not file_path.is_file():
            continue

        filename = file_path.name

        # Пропускаем системные файлы без логирования
        if is_system_file(filename):
            system_files_count += 1
            continue

        # Получаем относительный путь для красивого вывода
        try:
            relative_path = file_path.relative_to(directory)
        except ValueError:
            relative_path = file_path

        # Приоритет 1: Попытка получить дату из EXIF
        dt = get_exif_datetime(str(file_path))
        source = None

        if dt is not None:
            source = "EXIF"
            from_exif_count += 1
        else:
            # Приоритет 2: Попытка распарсить имя файла
            dt = parse_datetime_from_filename(filename)
            if dt is not None:
                source = "filename"
                from_filename_count += 1

        if dt is None:
            skipped += 1
            skipped_files.append(str(file_path.absolute()))
            print(f"ПРОПУЩЕН: {relative_path} (нет EXIF и неподходящий формат имени)")
            continue

        try:
            set_file_times(str(file_path), dt)
            processed += 1
            print(f"ОБРАБОТАН [{source:8}]: {relative_path} -> {dt.strftime('%Y-%m-%d %H:%M:%S')}")
        except Exception as e:
            skipped += 1
            skipped_files.append(f"{file_path.absolute()} - ERROR: {str(e)}")
            print(f"ОШИБКА: {relative_path} - {e}")

    print("-" * 80)
    print(f"Обработано файлов: {processed}")
    if from_exif_count > 0:
        print(f"  - из EXIF: {from_exif_count}")
    if from_filename_count > 0:
        print(f"  - из имени файла: {from_filename_count}")
    print(f"Пропущено файлов: {skipped}")
    if system_files_count > 0:
        print(f"Проигнорировано системных файлов: {system_files_count}")

    # Запись пропущенных файлов в лог
    if skipped_files:
        log_path = directory / log_file
        with open(log_path, 'w', encoding='utf-8') as f:
            f.write("Пропущенные файлы:\n")
            f.write("=" * 80 + "\n")
            for skipped_file in skipped_files:
                f.write(f"{skipped_file}\n")
        print(f"\nСписок пропущенных файлов записан в: {log_path}")


def main():
    """Главная функция."""
    if len(sys.argv) < 2:
        print("Использование: python set_file_dates.py <путь_к_директории> [--no-recursive]")
        print("\nПараметры:")
        print("  <путь_к_директории>  - путь к папке с файлами")
        print("  --no-recursive       - обработать только файлы в корневой директории")
        print("                         (по умолчанию обрабатываются все поддиректории)")
        print("\nПримеры:")
        print("  python set_file_dates.py /path/to/photos")
        print("  python set_file_dates.py . --no-recursive")
        sys.exit(1)

    directory_path = sys.argv[1]

    # Проверка флага рекурсивности
    recursive = '--no-recursive' not in sys.argv

    # Проверка наличия библиотеки Pillow для EXIF
    if not HAS_PIL:
        print("Предупреждение: библиотека Pillow не установлена.")
        print("Для чтения дат из EXIF метаданных фотографий установите:")
        print("  pip install Pillow")
        print("\nБез неё будут обрабатываться только имена файлов.")
        print("-" * 80)

    # Проверка наличия библиотеки для Windows
    if sys.platform == 'win32' and not HAS_WIN32:
        print("Предупреждение: для установки времени создания на Windows")
        print("рекомендуется установить библиотеку pywin32:")
        print("  pip install pywin32")
        print("\nБез неё будет установлено только время модификации.")
        print("-" * 80)

    process_directory(directory_path, recursive=recursive)


if __name__ == "__main__":
    main()



