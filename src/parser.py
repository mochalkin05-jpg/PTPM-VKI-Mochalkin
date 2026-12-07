import requests
from bs4 import BeautifulSoup, FeatureNotFound


class ForumParser:
    def parse_page(self, url: str):
        response = requests.get(url, headers={"User-Agent": "PTPM-ForumParser/1.0"}, timeout=30)
        response.raise_for_status()
        return self.parse_html(response.content)

    def parse_html(self, html):
        try:
            soup = BeautifulSoup(html, "lxml")
        except FeatureNotFound:
            soup = BeautifulSoup(html, "html.parser")
        comments = []
        for row in soup.select("tr.comtr[id]"):
            author = row.select_one(".hnuser, .comhead a[href^='user?id=']")
            message = row.select_one(".commtext")
            if row["id"].isascii() and row["id"].isdigit() and author and message:
                comments.append({"id": int(row["id"]), "name": author.get_text(strip=True),
                                 "message": message.decode_contents()})
        return comments

    def save_to_db(self, parsed_data, repository):
        for comment in parsed_data:
            existing = repository.get_by_id(comment["id"])
            if existing is None:
                repository.add(comment["id"], comment["name"], comment["message"])
            elif existing["name"] != comment["name"]:
                raise ValueError(f"Автор комментария {comment['id']} изменился")
            elif existing["message"] != comment["message"]:
                repository.update(comment["id"], comment["message"])
