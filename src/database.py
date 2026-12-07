import sqlite3


def _check_id(value):
    if type(value) is not int:
        raise TypeError("ID должен быть целым числом")
    if not -(2**63) <= value < 2**63:
        raise ValueError("ID вне диапазона SQLite INTEGER")


def _check_text(value, limit):
    if not isinstance(value, str):
        raise TypeError("Ожидается строка")
    if len(value) > limit:
        raise ValueError(f"Допустимо не более {limit} символов")


class DatabaseRepository:
    def __init__(self, path):
        self._db = sqlite3.connect(path)
        self._db.row_factory = sqlite3.Row
        self._db.execute("""
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL CHECK(length(name) <= 256),
                message TEXT NOT NULL CHECK(length(message) <= 8096)
            )
        """)

    def close(self):
        self._db.close()

    def add(self, comment_id: int, username: str, message: str):
        _check_id(comment_id)
        _check_text(username, 256)
        _check_text(message, 8096)
        with self._db:
            self._db.execute("INSERT INTO comments VALUES (?, ?, ?)",
                             (comment_id, username, message))
        return True

    def get_by_id(self, comment_id: int):
        _check_id(comment_id)
        row = self._db.execute("SELECT * FROM comments WHERE id = ?", (comment_id,)).fetchone()
        return dict(row) if row is not None else None

    def get_by_name(self, username: str):
        _check_text(username, 256)
        rows = self._db.execute("SELECT * FROM comments WHERE name = ? ORDER BY id", (username,))
        return [dict(row) for row in rows]

    def update(self, comment_id: int, new_message: str):
        _check_id(comment_id)
        _check_text(new_message, 8096)
        with self._db:
            result = self._db.execute("UPDATE comments SET message = ? WHERE id = ?",
                                      (new_message, comment_id))
            if not result.rowcount:
                raise KeyError(comment_id)

    def delete(self, comment_id: int):
        _check_id(comment_id)
        with self._db:
            result = self._db.execute("DELETE FROM comments WHERE id = ?", (comment_id,))
            if not result.rowcount:
                raise KeyError(comment_id)
