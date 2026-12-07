# ЛР6. UI-тесты Search Filter

Объект страницы в `src/pages/search_filter.py` хранит локаторы и управляет четырьмя фильтрами. Сценарии в `tests/test_search_filter.py` работают с публичным учебным приложением GlobalSQA. Нужен Google Chrome и доступ к сайту и его CDN. При первом запуске Selenium Manager получает подходящий драйвер.

Целевой сайт — https://www.globalsqa.com/angularJs-protractor/SearchFilter/. Локальный сервер запускать не требуется.

## Запуск в Windows Git Bash

Откройте корень проекта. Команда `python --version` должна показать Python 3.13.x.

```bash
python -m venv venv && source venv/Scripts/activate
pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Для фонового прогона выполните `HEADLESS=1 python -m unittest discover -s tests -v`.

Из активированного окружения пересоздать его с нуля можно одной командой:

```bash
deactivate && rm -rf venv && python -m venv venv && source venv/Scripts/activate && pip install -r requirements.txt
```

## На защите

- Каждый тест открывает собственный видимое окно Chrome и завершает сессию.
- Объект страницы ожидает появления настоящих транзакций после загрузки AngularJS.
- Сценарии проверяют оба счёта, оба типа операции, поиск по получателю и специальный фильтр расходов.
- Пересечение условий проверяется по списку получателей с учётом порядка и повторов.
- Сброс очищает два текстовых поля и переводит оба списка в исходное состояние.
