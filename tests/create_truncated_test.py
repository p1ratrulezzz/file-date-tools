#!/usr/bin/env python3
"""
Создает тестовую структуру с обрезанными именами (как в Google Takeout)
"""

import json
from pathlib import Path


def create_test_truncated_names(test_dir="test_truncated_names"):
    """Создает тестовую структуру с обрезанными именами файлов."""

    # Создаем тестовую директорию
    test_path = Path(test_dir)
    test_path.mkdir(exist_ok=True)

    print(f"Создание тестовой структуры с обрезанными именами в: {test_path.absolute()}")
    print("=" * 80)

    # Тестовые пары: (json_filename, media_filename, timestamp)
    test_pairs = [
        (
            "Screen_Recording_20211114-150347_ES File Explo.json",
            "Screen_Recording_20211114-150347_ES File Explor.mp4",
            1636897427
        ),
        (
            "Screen_Recording_20211114-150503_ES File Explo.json",
            "Screen_Recording_20211114-150503_ES File Explor.mp4",
            1636897503
        ),
        (
            "Screen_Recording_20211114-150708_SecSoundPicke.json",
            "Screen_Recording_20211114-150708_SecSoundPicker.mp4",
            1636897628
        ),
        (
            "Very_Long_Screenshot_Name_With_Many_Character.json",
            "Very_Long_Screenshot_Name_With_Many_Characters.jpg",
            1632826583
        ),
    ]

    print("\nСоздание файлов с несовпадающими именами:")
    for json_name, media_name, timestamp in test_pairs:
        # Создаем медиафайл
        media_file = test_path / media_name
        media_file.touch()

        # Создаем JSON файл
        json_file = test_path / json_name
        json_data = {
            "title": media_name,  # В title обычно полное имя
            "description": "",
            "photoTakenTime": {
                "timestamp": str(timestamp),
                "formatted": "Photo taken"
            },
            "creationTime": {
                "timestamp": str(timestamp),
                "formatted": "Created"
            },
            "photoLastModifiedTime": {
                "timestamp": str(timestamp + 1000),
                "formatted": "Last modified"
            }
        }

        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(json_data, f, indent=2, ensure_ascii=False)

        print(f"\n  JSON:  {json_name}")
        print(f"  MEDIA: {media_name}")
        print(f"  Совпадают? {'✓' if json_name[:-5] == media_name.rsplit('.', 1)[0] else '✗ НЕТ'}")

    print("\n" + "=" * 80)
    print(f"Тестовая структура создана в: {test_path.absolute()}")
    print(f"\nТеперь запустите:")
    print(f"  python3 google_takeout_dates.py {test_dir}")


if __name__ == "__main__":
    create_test_truncated_names()

