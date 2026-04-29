#!/usr/bin/env python3
"""
Комбинированный скрипт для максимального покрытия обработки дат файлов.
Последовательно применяет все методы получения дат.
"""

import sys
import subprocess
from pathlib import Path


def run_script(script_name, directory):
    """
    Запускает указанный скрипт для обработки директории.

    Args:
        script_name: имя скрипта для запуска
        directory: путь к директории
    """
    # Скрипты находятся в той же директории (src/)
    script_path = Path(__file__).parent / script_name

    if not script_path.exists():
        print(f"Ошибка: скрипт {script_name} не найден в {script_path.parent}")
        return False

    print("\n" + "=" * 80)
    print(f"Запуск: {script_name}")
    print("=" * 80 + "\n")

    try:
        result = subprocess.run(
            [sys.executable, str(script_path), directory],
            check=True
        )
        return result.returncode == 0
    except subprocess.CalledProcessError as e:
        print(f"Ошибка при выполнении {script_name}: {e}")
        return False
    except FileNotFoundError:
        print(f"Ошибка: Python не найден")
        return False


def main():
    """Главная функция."""
    if len(sys.argv) < 2:
        print("Комбинированная обработка дат файлов")
        print("=" * 80)
        print("\nИспользование: python process_all_dates.py <путь_к_директории>")
        print("\nОписание:")
        print("  Последовательно применяет все методы получения дат:")
        print("  1. Google Takeout метаданные (JSON файлы)")
        print("  2. EXIF метаданные фотографий")
        print("  3. Парсинг имен файлов")
        print("\nПримеры:")
        print("  python3 process_all_dates.py /path/to/google_takeout")
        print("  python3 process_all_dates.py ~/Photos")
        sys.exit(1)

    directory_path = sys.argv[1]

    # Проверка существования директории
    directory = Path(directory_path)
    if not directory.exists() or not directory.is_dir():
        print(f"Ошибка: {directory_path} не является директорией")
        sys.exit(1)

    print("=" * 80)
    print("КОМБИНИРОВАННАЯ ОБРАБОТКА ДАТ ФАЙЛОВ")
    print("=" * 80)
    print(f"\nДиректория: {directory.absolute()}")
    print("\nПоследовательность обработки:")
    print("  1. Google Takeout метаданные (JSON)")
    print("  2. EXIF + имена файлов")
    print("\nЭто обеспечит максимальное покрытие для всех типов файлов.")
    print("=" * 80)

    success_count = 0

    # Шаг 1: Обработка Google Takeout метаданных
    if run_script("google_takeout_dates.py", directory_path):
        success_count += 1

    # Шаг 2: Обработка через EXIF и имена файлов
    if run_script("set_file_dates.py", directory_path):
        success_count += 1

    # Финальная статистика
    print("\n" + "=" * 80)
    print("ОБРАБОТКА ЗАВЕРШЕНА")
    print("=" * 80)
    print(f"Успешно выполнено скриптов: {success_count} из 2")

    if success_count == 2:
        print("\n✓ Все файлы обработаны!")
        print("\nРекомендации:")
        print("  - Проверьте логи: google_takeout_processing.log и skipped_files.log")
        print("  - Файлы без дат в метаданных, EXIF и именах остались без изменений")
    else:
        print("\n⚠ Некоторые скрипты завершились с ошибками")
        print("  Проверьте вывод выше для деталей")

    print("=" * 80)


if __name__ == "__main__":
    main()

