from contextlib import closing
from pathlib import Path

from requests import RequestException

from src.database import DatabaseRepository
from src.parser import ForumParser


def main(path=Path(__file__).resolve().with_name("forum.db")):
    parser = ForumParser()
    try:
        comments = parser.parse_page("https://news.ycombinator.com/item?id=8863")
    except RequestException as exc:
        print(f"Запрос к Hacker News не выполнен ({type(exc).__name__}): {exc}")
        comments = []
    if comments:
        print("Источник: обсуждение Hacker News")
    else:
        fixture = Path(__file__).resolve().parent / "tests" / "fixtures" / "thread.html"
        print("Нет данных с сайта. Источник: локальный слепок thread.html")
        comments = parser.parse_html(fixture.read_bytes())

    with closing(DatabaseRepository(path)) as repository:
        parser.save_to_db(comments, repository)
        print(f"Обработано комментариев: {len(comments)}. База: {path.name}")
        record = repository.get_by_id(comments[0]["id"])
        print(f"#{record['id']} {record['name']}: {record['message'][:160]}")


if __name__ == "__main__":
    main()
