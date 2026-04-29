#!/usr/bin/env python3
"""
Тестовый скрипт для проверки чтения EXIF метаданных
"""

import sys
from pathlib import Path

try:
    from PIL import Image
    from PIL.ExifTags import TAGS
    HAS_PIL = True
except ImportError:
    HAS_PIL = False
    print("Ошибка: библиотека Pillow не установлена")
    print("Установите: pip install Pillow")
    sys.exit(1)

from datetime import datetime


def get_exif_datetime(filepath):
    """
    Извлекает дату и время из EXIF метаданных фотографии.

    Args:
        filepath: путь к файлу изображения

    Returns:
        datetime object или None если EXIF недоступен или дата не найдена
    """
    try:
        image = Image.open(filepath)
        exif_data = image._getexif()

        if exif_data is None:
            return None, "Нет EXIF данных"

        # Ищем теги с датой/временем
        # 36867 = DateTimeOriginal (дата съемки)
        # 36868 = DateTimeDigitized (дата оцифровки)
        # 306 = DateTime (дата изменения)
        date_tags = {
            36867: "DateTimeOriginal",
            36868: "DateTimeDigitized",
            306: "DateTime"
        }

        for tag_id, tag_name in date_tags.items():
            if tag_id in exif_data:
                date_str = exif_data[tag_id]
                # EXIF формат: "2017:12:09 23:38:15"
                try:
                    dt = datetime.strptime(date_str, '%Y:%m:%d %H:%M:%S')
                    return dt, f"Найден в {tag_name}"
                except (ValueError, TypeError):
                    continue

        return None, "Теги с датой не найдены"
    except (IOError, OSError) as e:
        return None, f"Ошибка чтения файла: {e}"
    except (AttributeError, KeyError) as e:
        return None, f"Ошибка парсинга EXIF: {e}"


def main():
    if len(sys.argv) < 2:
        print("Использование: python test_exif.py <путь_к_изображению_или_директории>")
        print("\nПример:")
        print("  python test_exif.py photo.jpg")
        print("  python test_exif.py /path/to/photos/")
        sys.exit(1)

    path = Path(sys.argv[1])

    if not path.exists():
        print(f"Ошибка: {path} не существует")
        sys.exit(1)

    files = []
    if path.is_file():
        files = [path]
    elif path.is_dir():
        # Поиск изображений в директории
        for ext in ['*.jpg', '*.jpeg', '*.JPG', '*.JPEG', '*.png', '*.PNG']:
            files.extend(path.glob(ext))

    if not files:
        print("Не найдено изображений для обработки")
        sys.exit(1)

    print(f"Найдено файлов: {len(files)}")
    print("=" * 80)

    has_exif = 0
    no_exif = 0

    for file_path in sorted(files)[:20]:  # Первые 20 файлов
        dt, info = get_exif_datetime(str(file_path))
        if dt:
            has_exif += 1
            print(f"✓ {file_path.name:40} -> {dt.strftime('%Y-%m-%d %H:%M:%S')} ({info})")
        else:
            no_exif += 1
            print(f"✗ {file_path.name:40} -> {info}")

    print("=" * 80)
    print(f"С EXIF датой: {has_exif}")
    print(f"Без EXIF даты: {no_exif}")


if __name__ == "__main__":
    main()

