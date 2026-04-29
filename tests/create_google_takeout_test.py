#!/usr/bin/env python3
"""
Создает тестовую структуру файлов Google Takeout для проверки google_takeout_dates.py
"""

import json
from pathlib import Path


def create_test_structure(test_dir="test_google_takeout"):
    """Создает тестовую структуру файлов Google Takeout."""

    # Создаем тестовую директорию
    test_path = Path(test_dir)
    test_path.mkdir(exist_ok=True)

    # Поддиректория
    subdir = test_path / "Photos"
    subdir.mkdir(exist_ok=True)

    print(f"Создание тестовой структуры Google Takeout в: {test_path.absolute()}")
    print("=" * 80)

    # Тестовые данные: [(имя_файла, photoTakenTime_timestamp, photoLastModifiedTime_timestamp)]
    test_files = [
        ("Screenshot_20210920-010836_YouTube.jpg", 1632826583, 1645421950),
        ("Screenshot_20210921-001722.jpg", 1632828012, 1645422000),
        ("PANO_20211107_140426.jpg", 1636295066, 1645422100),
        ("PXL_20211114_112353920.jpg", 1636887833, 1645422200),
    ]

    # Создаем файлы в корне
    print("\nКорневая директория:")
    for filename, taken_ts, modified_ts in test_files[:2]:
        # Создаем медиафайл
        media_file = test_path / filename
        media_file.touch()

        # Создаем JSON файл
        json_file = test_path / f"{filename}.json"
        json_data = {
            "title": filename,
            "description": "",
            "imageViews": "8",
            "creationTime": {
                "timestamp": str(taken_ts),
                "formatted": "Created"
            },
            "photoTakenTime": {
                "timestamp": str(taken_ts),
                "formatted": "Photo taken"
            },
            "geoData": {
                "latitude": 0.0,
                "longitude": 0.0,
                "altitude": 0.0,
                "latitudeSpan": 0.0,
                "longitudeSpan": 0.0
            },
            "photoLastModifiedTime": {
                "timestamp": str(modified_ts),
                "formatted": "Last modified"
            }
        }

        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(json_data, f, indent=2, ensure_ascii=False)

        print(f"  ✓ {filename}")
        print(f"    + {filename}.json")

    # Создаем файлы в поддиректории
    print(f"\nПоддиректория '{subdir.name}':")
    for filename, taken_ts, modified_ts in test_files[2:]:
        # Создаем медиафайл
        media_file = subdir / filename
        media_file.touch()

        # Создаем JSON файл
        json_file = subdir / f"{filename}.json"
        json_data = {
            "title": filename,
            "description": "",
            "imageViews": "15",
            "creationTime": {
                "timestamp": str(taken_ts),
                "formatted": "Created"
            },
            "photoTakenTime": {
                "timestamp": str(taken_ts),
                "formatted": "Photo taken"
            },
            "geoData": {
                "latitude": 55.7558,
                "longitude": 37.6173,
                "altitude": 0.0,
                "latitudeSpan": 0.0,
                "longitudeSpan": 0.0
            },
            "photoLastModifiedTime": {
                "timestamp": str(modified_ts),
                "formatted": "Last modified"
            }
        }

        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(json_data, f, indent=2, ensure_ascii=False)

        print(f"  ✓ {filename}")
        print(f"    + {filename}.json")

    # Создаем JSON без медиафайла (orphan)
    print(f"\nОрфанные файлы (только JSON, без медиафайла):")
    orphan_json = test_path / "orphan_file.jpg.json"
    orphan_data = {
        "title": "orphan_file.jpg",
        "photoTakenTime": {
            "timestamp": "1632826583",
            "formatted": "Photo taken"
        }
    }
    with open(orphan_json, 'w', encoding='utf-8') as f:
        json.dump(orphan_data, f, indent=2, ensure_ascii=False)
    print(f"  ⚠ orphan_file.jpg.json (без медиафайла)")

    # Создаем медиафайл без JSON
    print(f"\nОрфанные файлы (медиафайл без JSON):")
    orphan_media = test_path / "no_json_file.mp4"
    orphan_media.touch()
    print(f"  ⚠ no_json_file.mp4 (без JSON)")

    print("\n" + "=" * 80)
    print(f"Тестовая структура создана в: {test_path.absolute()}")
    print(f"\nТеперь запустите:")
    print(f"  python3 google_takeout_dates.py {test_dir}")


if __name__ == "__main__":
    create_test_structure()

