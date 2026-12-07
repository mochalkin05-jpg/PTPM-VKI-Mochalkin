from contextlib import closing
from pathlib import Path

from src.database import DatabaseRepository
from src.parser import ForumParser


def main():
    parser = ForumParser()
    comments = parser.parse_page("https://news.ycombinator.com/item?id=8863")
    if not comments:
        raise RuntimeError("Страница не содержит доступных комментариев")
    path = Path(__file__).resolve().with_name("forum.db")
    with closing(DatabaseRepository(path)) as repository:
        parser.save_to_db(comments, repository)
        print(f"Обработано комментариев: {len(comments)}. База: {path.name}")
        record = repository.get_by_id(comments[0]["id"])
        print(f"#{record['id']} {record['name']}: {record['message'][:160]}")


if __name__ == "__main__":
    main()
