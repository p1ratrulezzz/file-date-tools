# Публикация пакета на PyPI
## ✅ Сборка завершена успешно!
Пакет `file-dates-tools` готов к публикации.
## 📦 Собранные файлы
```
dist/
├── file_dates_tools-1.0.0-py3-none-any.whl  (17K) - Wheel пакет
└── file_dates_tools-1.0.0.tar.gz            (28K) - Source distribution
```
## 🚀 Шаги для публикации на PyPI
### 1. Регистрация на PyPI
- Основной PyPI: https://pypi.org/account/register/
- Тестовый PyPI: https://test.pypi.org/account/register/
### 2. Настройка учетных данных
Создайте API токен на https://pypi.org/manage/account/token/
Создайте файл `~/.pypirc`:
```ini
[distutils]
index-servers =
    pypi
    testpypi
[pypi]
username = __token__
password = pypi-YOUR-TOKEN-HERE
[testpypi]
repository = https://test.pypi.org/legacy/
username = __token__
password = pypi-YOUR-TEST-TOKEN-HERE
```
Установите права:
```bash
chmod 600 ~/.pypirc
```
### 3. Тестирование на Test PyPI (РЕКОМЕНДУЕТСЯ)
```bash
cd /home/p1ratrulezzz/www/hosts/lk-payform-api.loc/file-dates-tools
# Загрузить на Test PyPI
twine upload --repository testpypi dist/*
# Установить из Test PyPI для проверки
pip3 install --index-url https://test.pypi.org/simple/ \
    --extra-index-url https://pypi.org/simple/ \
    file-dates-tools
# Протестировать команды
google-takeout-dates /path/to/directory
set-file-dates /path/to/photos
process-all-dates /path/to/directory
# Удалить тестовую версию
pip3 uninstall file-dates-tools
```
### 4. Публикация на PyPI
```bash
# Загрузить на настоящий PyPI
twine upload dist/*
```
### 5. Проверка публикации
После успешной публикации:
1. Откройте https://pypi.org/project/file-dates-tools/
2. Про, что страница отображается правильно
3. Установите пакет:
```bash
# С любого компьютера в мире
pip install file-dates-tools
# С EXIF поддержкой
pip install file-dates-tools[exif]
# Со всеми опциями
pip install file-dates-tools[all]
```
## 📝 Обновление версии
При следующем релизе:
1. Обновите версию в `pyproject.toml` и `src/file_dates_tools/__init__.py`
2. Обновите `CHANGELOG.md`
3. Очистите старые сборки:
```bash
rm -rf build/ dist/ src/*.egg-info/
```
4. Пересоберите:
```bash
python3 -m build
```
5. Загрузите новую версию:
```bash
twine upload dist/*
```
## ✨ После публикации
Пакет будет доступен для установки:
```bash
pip install file-dates-tools
```
Команды будут доступны глобально:
```bash
google-takeout-dates /path/to/google_takeout
set-file-dates /path/to/photos
process-all-dates /path/to/directory
test-exif photo.jpg
```
## 📊 Статистика
После публикации доступна статистика на:
- https://pypi.org/project/file-dates-tools/
- https://pepy.tech/project/file-dates-tools
## 🔗 Badge для README
Добавьте в README.md:
```markdown
[![PyPI version](https://badge.fury.io/py/file-dates-tools.svg)](https://badge.fury.io/py/file-dates-tools)
[![Downloads](https://pepy.tech/badge/file-dates-tools)](https://pepy.tech/project/file-dates-tools)
```
## 🎉 Готово!
Ваш пакет теперь доступен глобально для всех пользователей Python!
