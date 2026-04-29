#!/usr/bin/env python3
"""
Скрипт для создания тестовых файлов для проверки set_file_dates.py
"""

import os
from pathlib import Path

def create_test_files(test_dir="test_photos"):
    """Создает тестовые файлы с разными форматами имён."""

    # Создаем тестовую директорию
    test_path = Path(test_dir)
    test_path.mkdir(exist_ok=True)

    # Создаем поддиректории
    subdir1 = test_path / "2017_year"
    subdir2 = test_path / "2018_year"
    subdir3 = test_path / "other"

    subdir1.mkdir(exist_ok=True)
    subdir2.mkdir(exist_ok=True)
    subdir3.mkdir(exist_ok=True)

    # Файлы в корневой директории с правильным форматом
    root_correct = [
        "2019-03-25 14-22-10.jpg",  # Дефисы в времени
        "2020-06-20 08.45.30.mp4",  # Точки в времени
    ]

    # Файлы в поддиректории 2017_year
    subdir1_files = [
        "2017-12-09 23-38-15.JPG",    # Дефисы в времени
        "2017-08-15 10.20.30.png",    # Точки в времени
        "._systemfile",                # Системный файл macOS
    ]

    # Файлы в поддиректории 2018_year
    subdir2_files = [
        "2018-01-15 12.30.00.PNG",       # Точки в времени
        "2018-05-20 18-45-55.jpg",       # Дефисы в времени
        "2018-03-10 09.15.20-1.jpg",     # С суффиксом -1
        "2018-03-10 09.15.20-2.jpg",     # С суффиксом -2
    ]

    # Файлы с неправильным форматом
    other_files = [
        "vacation.jpg",
        "IMG_1234.jpg",
        "2017_12_09.jpg",
        "photo.png",
        "09-12-2017.jpg",
        "._hidden_file",  # Системный файл macOS
        "Thumbs.db",  # Системный файл Windows
    ]

    print(f"Создание тестовых файлов в директории: {test_path.absolute()}")
    print("=" * 80)

    # Создаем файлы в корне
    print("\nКорневая директория - файлы с ПРАВИЛЬНЫМ форматом:")
    for filename in root_correct:
        filepath = test_path / filename
        filepath.touch()
        print(f"  ✓ {filename}")

    # Создаем файлы в поддиректории 2017
    print(f"\nПоддиректория '{subdir1.name}':")
    for filename in subdir1_files:
        filepath = subdir1 / filename
        filepath.touch()
        if filename.startswith('._'):
            print(f"  ⊗ {filename} (системный файл)")
        else:
            print(f"  ✓ {filename}")

    # Создаем файлы в поддиректории 2018
    print(f"\nПоддиректория '{subdir2.name}':")
    for filename in subdir2_files:
        filepath = subdir2 / filename
        filepath.touch()
        print(f"  ✓ {filename}")

    # Создаем файлы с неправильным форматом
    print(f"\nПоддиректория '{subdir3.name}' - файлы с НЕПРАВИЛЬНЫМ форматом:")
    for filename in other_files:
        filepath = subdir3 / filename
        filepath.touch()
        if filename.startswith('._') or filename.lower() in ['thumbs.db']:
            print(f"  ⊗ {filename} (системный файл)")
        else:
            print(f"  ✗ {filename}")

    total_correct = len(root_correct) + len([f for f in subdir1_files if not f.startswith('._')]) + len(subdir2_files)
    total_incorrect = len([f for f in other_files if not (f.startswith('._') or f.lower() in ['thumbs.db'])])
    total_system = len([f for f in subdir1_files if f.startswith('._')]) + len([f for f in other_files if f.startswith('._') or f.lower() in ['thumbs.db']])

    print("\n" + "=" * 80)
    print(f"Всего создано файлов: {total_correct + total_incorrect + total_system}")
    print(f"  - С правильным форматом: {total_correct}")
    print(f"  - С неправильным форматом: {total_incorrect}")
    print(f"  - Системных файлов: {total_system}")
    print(f"\nТеперь запустите:")
    print(f"  python3 set_file_dates.py {test_dir}")
    print(f"  python3 set_file_dates.py {test_dir} --no-recursive  # без поддиректорий")


if __name__ == "__main__":
    create_test_files()

