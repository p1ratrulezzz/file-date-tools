# File Dates Tools - Структура проекта

## 📁 Структура репозитория

```
file-dates-tools/
├── src/                                    # Основные скрипты
│   ├── google_takeout_dates.py            # Google Takeout JSON метаданные
│   ├── set_file_dates.py                  # EXIF + имена файлов
│   └── process_all_dates.py               # Комбинированная обработка
│
├── tests/                                  # Тестовые и вспомогательные скрипты
│   ├── test_exif.py                       # Проверка EXIF метаданных
│   ├── create_google_takeout_test.py      # Тестовые данные Google Takeout
│   ├── create_truncated_test.py           # Тест обрезанных имен
│   └── create_test_files.py               # Общие тестовые данные
│
├── docs/                                   # Документация
│   ├── GOOGLE_TAKEOUT_README.md           # Детали Google Takeout скрипта
│   └── SET_FILE_DATES_README.md           # Детали EXIF + имена файлов
│
├── README.md                               # Главная документация
├── INSTALL.md                             # Инструкция по установке
├── EXAMPLES.md                            # Примеры использования
├── CONTRIBUTING.md                        # Руководство для контрибьюторов
├── CHANGELOG.md                           # История изменений
├── LICENSE                                # MIT License
├── requirements.txt                       # Python зависимости
└── .gitignore                            # Git ignore правила
```

## 🎯 Назначение файлов

### Основные скрипты (src/)

**google_takeout_dates.py**
- Обработка JSON метаданных из Google Takeout
- Умное сопоставление файлов (обрезанные имена, суффиксы)
- Приоритет: photoTakenTime → creationTime → photoLastModifiedTime

**set_file_dates.py**
- Чтение дат из EXIF метаданных (приоритет #1)
- Парсинг дат из имен файлов (резерв)
- Поддержка форматов: `YYYY-MM-DD HH-MM-SS` и `YYYY-MM-DD HH.MM.SS`
- Автоматическое игнорирование системных файлов

**process_all_dates.py**
- Последовательный запуск google_takeout_dates.py и set_file_dates.py
- Максимальное покрытие всех типов файлов

### Тестовые скрипты (tests/)

**test_exif.py**
- Проверяет наличие EXIF метаданных в изображениях
- Показывает какие теги найдены

**create_google_takeout_test.py**
- Создает тестовую структуру Google Takeout
- Полезно для проверки перед использованием на реальных данных

**create_truncated_test.py**
- Тест обрезанных имен файлов
- Симулирует случаи когда Google Takeout обрезает длинные имена

**create_test_files.py**
- Создает общую тестовую структуру
- Разные форматы имен и EXIF данные

### Документация

**README.md**
- Главная страница проекта
- Быстрый старт
- Сравнение скриптов
- Ссылки на детальную документацию

**INSTALL.md**
- Требования
- Установка зависимостей
- Решение проблем
- Проверка установки

**EXAMPLES.md**
- Практические примеры использования
- Workflow для разных сценариев
- Интеграция с другими инструментами

**docs/GOOGLE_TAKEOUT_README.md**
- Детальное описание работы с Google Takeout
- Формат JSON метаданных
- Особенности обработки

**docs/SET_FILE_DATES_README.md**
- Детальное описание EXIF и имен файлов
- Поддерживаемые форматы
- Примеры паттернов

**CONTRIBUTING.md**
- Как внести вклад в проект
- Стиль кода
- Процесс создания Pull Request

**CHANGELOG.md**
- История версий
- Список изменений
- Планы на будущее

## 🚀 Как использовать

### Для конечного пользователя

1. Читать: `README.md` → `INSTALL.md` → `EXAMPLES.md`
2. Установить зависимости
3. Запустить нужный скрипт из `src/`

### Для разработчика

1. Читать: `README.md` → `CONTRIBUTING.md`
2. Fork & clone репозиторий
3. Тестировать изменения скриптами из `tests/`
4. Обновлять документацию в `docs/`
5. Создать Pull Request

## 📊 Статистика проекта

- **Основных скриптов**: 3
- **Тестовых скриптов**: 4
- **Документов**: 7
- **Строк кода**: ~800 (Python)
- **Строк документации**: ~1500 (Markdown)

## 🔗 Связь между компонентами

```
process_all_dates.py
    ├── → google_takeout_dates.py
    │     └── обрабатывает JSON → устанавливает даты
    │
    └── → set_file_dates.py
          ├── читает EXIF → устанавливает даты
          └── парсит имена → устанавливает даты
```

## 📦 Выходные файлы при работе

```
your-photos-directory/
├── photo1.jpg                             # Обработанный файл
├── photo2.mp4                             # Обработанный файл
├── google_takeout_processing.log          # Лог Google Takeout
└── skipped_files.log                      # Лог EXIF + имена
```

## 🎓 Обучающий путь

1. **Новичок**: `README.md` → `INSTALL.md` → запуск `src/process_all_dates.py`
2. **Продвинутый**: `EXAMPLES.md` → использование отдельных скриптов
3. **Эксперт**: чтение исходников → модификация → `CONTRIBUTING.md`

## ✅ Готовность к публикации

- ✅ Структурированный код
- ✅ Детальная документация
- ✅ Примеры использования
- ✅ Тестовые скрипты
- ✅ Лицензия (MIT)
- ✅ .gitignore
- ✅ Contributing guide
- ✅ Changelog

Проект готов к публикации на GitHub!

