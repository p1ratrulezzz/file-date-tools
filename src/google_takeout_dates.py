#!/usr/bin/env python3
"""
Скрипт для установки дат файлов на основе метаданных Google Takeout (JSON).
Google Takeout создает JSON файлы с метаданными для каждого медиафайла.
"""

import os
import sys
import json
from datetime import datetime
from pathlib import Path

# Для установки времени создания в Windows
try:
    import win32file
    import win32con
    import pywintypes
    HAS_WIN32 = True
except ImportError:
    HAS_WIN32 = False


def set_file_times(filepath, dt_modified, dt_created=None):
    """
    Устанавливает время создания и изменения файла.

    Args:
        filepath: путь к файлу
        dt_modified: datetime объект с датой модификации
        dt_created: datetime объект с датой создания (опционально)
    """
    if dt_created is None:
        dt_created = dt_modified

    timestamp_modified = dt_modified.timestamp()
    timestamp_created = dt_created.timestamp()

    # Установка времени доступа и модификации (работает на всех ОС)
    os.utime(filepath, (timestamp_modified, timestamp_modified))

    # Установка времени создания (только для Windows)
    if HAS_WIN32 and sys.platform == 'win32':
        try:
            wintime = pywintypes.Time(timestamp_created)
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


def parse_google_takeout_json(json_path):
    """
    Парсит JSON файл Google Takeout и извлекает даты.

    Args:
        json_path: путь к JSON файлу

    Returns:
        tuple (datetime_taken, datetime_modified) или (None, None) при ошибке
    """
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # Приоритет 1: photoTakenTime (дата съемки)
        dt_taken = None
        if 'photoTakenTime' in data and 'timestamp' in data['photoTakenTime']:
            timestamp = int(data['photoTakenTime']['timestamp'])
            dt_taken = datetime.fromtimestamp(timestamp)

        # Приоритет 2: creationTime (дата создания)
        if dt_taken is None and 'creationTime' in data and 'timestamp' in data['creationTime']:
            timestamp = int(data['creationTime']['timestamp'])
            dt_taken = datetime.fromtimestamp(timestamp)

        # Дата последнего изменения
        dt_modified = None
        if 'photoLastModifiedTime' in data and 'timestamp' in data['photoLastModifiedTime']:
            timestamp = int(data['photoLastModifiedTime']['timestamp'])
            dt_modified = datetime.fromtimestamp(timestamp)

        # Если нет даты изменения, используем дату съемки
        if dt_modified is None:
            dt_modified = dt_taken

        return dt_taken, dt_modified

    except (json.JSONDecodeError, KeyError, ValueError, IOError) as e:
        return None, None


def find_media_file(json_path):
    """
    Находит медиафайл, соответствующий JSON файлу.
    Google Takeout может обрезать длинные имена по-разному для JSON и медиафайлов,
    поэтому ищем по префиксу имени.

    Args:
        json_path: Path объект JSON файла

    Returns:
        Path объект медиафайла или None если не найден
    """
    # Убираем .json из имени
    if not json_path.name.endswith('.json'):
        return None

    base_name = json_path.name[:-5]  # Убираем .json

    # Стратегия 1: Точное совпадение
    exact_match = json_path.parent / base_name
    if exact_match.exists() and exact_match.is_file():
        return exact_match

    # Стратегия 2: Поиск по префиксу (для обрезанных имен)
    # Google Takeout обрезает длинные имена, но делает это по-разному для JSON и медиафайлов
    # Ищем файлы, которые начинаются с того же префикса (минимум 30 символов)

    # Определяем длину префикса для поиска
    # Используем минимум 30 символов или всю длину, если имя короче
    prefix_length = min(len(base_name), 40)
    search_prefix = base_name[:prefix_length]

    # Ищем файлы в той же директории
    candidates = []
    for file_path in json_path.parent.iterdir():
        if file_path.is_file() and file_path != json_path:
            # Пропускаем другие JSON файлы
            if file_path.name.endswith('.json'):
                continue

            # Проверяем, начинается ли имя файла с нашего префикса
            if file_path.name.startswith(search_prefix):
                candidates.append(file_path)

    # Если найден ровно один кандидат - возвращаем его
    if len(candidates) == 1:
        return candidates[0]

    # Если найдено несколько кандидатов - выбираем наиболее похожий
    if len(candidates) > 1:
        # Сортируем по схожести имени (наименьшая разница в длине)
        candidates.sort(key=lambda x: abs(len(x.name) - len(base_name)))
        return candidates[0]

    return None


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
    return False


def process_directory(directory_path, log_file='google_takeout_processing.log'):
    """
    Обрабатывает все JSON файлы Google Takeout в директории рекурсивно.

    Args:
        directory_path: путь к директории
        log_file: файл для записи логов
    """
    directory = Path(directory_path)

    if not directory.exists() or not directory.is_dir():
        print(f"Ошибка: {directory_path} не является директорией")
        return

    processed = 0
    skipped_no_media = 0
    skipped_no_date = 0
    skipped_error = 0
    json_files_found = 0

    skipped_files = []

    print(f"Обработка Google Takeout метаданных в директории: {directory_path}")
    print("Режим: РЕКУРСИВНЫЙ")
    print("-" * 80)

    # Ищем все .json файлы рекурсивно
    for json_path in directory.rglob('*.json'):
        json_files_found += 1

        # Пропускаем системные файлы
        if is_system_file(json_path.name):
            continue

        # Получаем относительный путь для красивого вывода
        try:
            relative_json_path = json_path.relative_to(directory)
        except ValueError:
            relative_json_path = json_path

        # Ищем соответствующий медиафайл
        media_path = find_media_file(json_path)

        if media_path is None:
            skipped_no_media += 1
            skipped_files.append(f"{json_path.absolute()} - медиафайл не найден")
            print(f"ПРОПУЩЕН: {relative_json_path} (медиафайл не найден)")
            continue

        # Получаем относительный путь медиафайла
        try:
            relative_media_path = media_path.relative_to(directory)
        except ValueError:
            relative_media_path = media_path

        # Парсим JSON и извлекаем даты
        dt_taken, dt_modified = parse_google_takeout_json(json_path)

        if dt_taken is None and dt_modified is None:
            skipped_no_date += 1
            skipped_files.append(f"{json_path.absolute()} - даты не найдены в JSON")
            print(f"ПРОПУЩЕН: {relative_json_path} (даты не найдены)")
            continue

        # Используем дату съемки, если есть, иначе дату модификации
        dt_to_set = dt_taken if dt_taken else dt_modified

        try:
            set_file_times(str(media_path), dt_to_set, dt_taken)
            processed += 1
            date_info = f"taken: {dt_taken.strftime('%Y-%m-%d %H:%M:%S')}" if dt_taken else ""
            if dt_modified and dt_modified != dt_taken:
                date_info += f", modified: {dt_modified.strftime('%Y-%m-%d %H:%M:%S')}"
            print(f"ОБРАБОТАН: {relative_media_path} -> {date_info}")
        except Exception as e:
            skipped_error += 1
            skipped_files.append(f"{media_path.absolute()} - ERROR: {str(e)}")
            print(f"ОШИБКА: {relative_media_path} - {e}")

    print("-" * 80)
    print(f"Найдено JSON файлов: {json_files_found}")
    print(f"Обработано медиафайлов: {processed}")
    print(f"Пропущено:")
    print(f"  - медиафайл не найден: {skipped_no_media}")
    print(f"  - даты не найдены: {skipped_no_date}")
    print(f"  - ошибки обработки: {skipped_error}")

    # Запись логов
    if skipped_files:
        log_path = directory / log_file
        with open(log_path, 'w', encoding='utf-8') as f:
            f.write("Пропущенные файлы Google Takeout:\n")
            f.write("=" * 80 + "\n")
            for skipped_file in skipped_files:
                f.write(f"{skipped_file}\n")
        print(f"\nЛог обработки записан в: {log_path}")


def main():
    """Главная функция."""
    if len(sys.argv) < 2:
        print("Использование: python google_takeout_dates.py <путь_к_директории>")
        print("\nОписание:")
        print("  Скрипт рекурсивно обрабатывает JSON файлы метаданных Google Takeout")
        print("  и устанавливает даты создания/изменения для соответствующих медиафайлов.")
        print("\nПримеры:")
        print("  python3 google_takeout_dates.py /path/to/google_takeout")
        print("  python3 google_takeout_dates.py .")
        sys.exit(1)

    directory_path = sys.argv[1]

    # Проверка наличия библиотеки для Windows
    if sys.platform == 'win32' and not HAS_WIN32:
        print("Предупреждение: для установки времени создания на Windows")
        print("рекомендуется установить библиотеку pywin32:")
        print("  pip install pywin32")
        print("\nБез неё будет установлено только время модификации.")
        print("-" * 80)

    process_directory(directory_path)


if __name__ == "__main__":
    main()

