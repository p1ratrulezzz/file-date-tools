# Contributing to File Dates Tools

Спасибо за интерес к проекту! Мы приветствуем любые улучшения.

## 🐛 Отчеты об ошибках

Если вы нашли ошибку:

1. Убедитесь, что это новая проблема (проверьте Issues)
2. Создайте Issue с описанием:
   - Версия Python
   - Операционная система
   - Шаги для воспроизведения
   - Ожидаемое поведение
   - Фактическое поведение
   - Логи/скриншоты

## ✨ Предложения улучшений

Для новых функций:

1. Создайте Issue с описанием функциональности
2. Дождитесь обсуждения
3. После одобрения создайте Pull Request

## 🔧 Pull Requests

1. Fork репозиторий
2. Создайте ветку (`git checkout -b feature/amazing-feature`)
3. Внесите изменения
4. Протестируйте код
5. Commit (`git commit -m 'Add amazing feature'`)
6. Push (`git push origin feature/amazing-feature`)
7. Создайте Pull Request

## 📝 Стиль кода

- Следуйте PEP 8
- Добавляйте docstrings к функциям
- Комментарии на русском или английском
- Понятные имена переменных

## 🧪 Тестирование

Перед PR протестируйте:

```bash
# Создать тестовые данные
python3 tests/create_google_takeout_test.py
python3 tests/create_truncated_test.py

# Запустить скрипты
python3 src/google_takeout_dates.py test_google_takeout
python3 src/set_file_dates.py test_photos
```

## 📚 Документация

При добавлении новой функции обновите:

- README.md (если меняется использование)
- docs/GOOGLE_TAKEOUT_README.md или docs/SET_FILE_DATES_README.md
- Docstrings в коде

## 🙏 Спасибо!

Каждый вклад ценен, даже небольшие исправления опечаток или улучшения документации!

