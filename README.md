# ЛР5. Парсинг обсуждения Hacker News

Класс `ForumParser` в `src/parser.py` читает страницу обсуждения, а `DatabaseRepository` в `src/database.py` работает с таблицей comments. Скрипт `main.py` сохраняет результат в `forum.db` рядом с собой. Для демо нужен интернет. Тесты в `tests/` используют локальный слепок разметки.

## Запуск на Windows

Из корня клонированной ветки в Git Bash выполните команды ниже. Вместо активации окружения можно выбрать `.venv/Scripts/python.exe` интерпретатором проекта в PyCharm.

```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python main.py
```

## На защите

- ID берётся из строки комментария, автор — из ссылки профиля, текст сохраняет внутренний HTML.
- Запрос задаёт User-Agent и тайм-аут. При отсутствии lxml используется html.parser.
- Репозиторий проверяет типы и длину до записи, использует SQL-параметры и транзакции.
- Тесты создают отдельную БД в памяти и подменяют HTTP-запрос. Повторный запуск обновляет изменённый текст по ID.
