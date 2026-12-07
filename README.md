# ЛР5. Парсинг обсуждения Hacker News

Класс `ForumParser` в `src/parser.py` читает страницу обсуждения, а `DatabaseRepository` в `src/database.py` работает с таблицей comments. Скрипт `main.py` сохраняет результат в `forum.db` рядом с собой. Если запрос завершится ошибкой или страница не содержит комментариев, демо прочитает tests/fixtures/thread.html. Тесты в `tests/` используют локальный слепок разметки.

## Запуск в Windows Git Bash

Откройте корень проекта. Команда `python --version` должна показать Python 3.13.x.

```bash
python -m venv venv && source venv/Scripts/activate
pip install -r requirements.txt
python -m unittest discover -s tests -v
python main.py
```

Из активированного окружения пересоздать его с нуля можно одной командой:

```bash
deactivate && rm -rf venv && python -m venv venv && source venv/Scripts/activate && pip install -r requirements.txt
```

## На защите

- ID берётся из строки комментария, автор — из ссылки профиля, текст сохраняет внутренний HTML.
- Запрос задаёт User-Agent и тайм-аут. При отсутствии lxml используется html.parser.
- Репозиторий проверяет типы и длину до записи, использует SQL-параметры и транзакции.
- Тесты создают отдельную БД в памяти и подменяют HTTP-запрос. Повторный запуск обновляет изменённый текст по ID.
- Консоль показывает источник данных, количество записей и сохранённый пример.
