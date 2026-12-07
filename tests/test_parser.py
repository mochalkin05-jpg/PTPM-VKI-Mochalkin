import unittest
from pathlib import Path
from unittest.mock import patch

import requests
from bs4 import BeautifulSoup, FeatureNotFound

from src.database import DatabaseRepository
from src.parser import ForumParser


class ParserTests(unittest.TestCase):
    def setUp(self):
        self.parser = ForumParser()
        self.html = Path(__file__).with_name("fixtures").joinpath("thread.html").read_bytes()
        self.expected = [
            {"id": 42, "name": "Аня", "message": "Текст <b>поста</b>"},
            {"id": 43, "name": "Max", "message": "Reply"},
        ]

    @patch("src.parser.requests.get")
    def test_parse_page_extracts_complete_comments(self, get):
        get.return_value.content = self.html
        self.assertEqual(self.parser.parse_page("https://example.org/thread"), self.expected)
        get.return_value.raise_for_status.assert_called_once_with()
        self.assertTrue(get.call_args.kwargs["headers"]["User-Agent"])

    @patch("src.parser.requests.get")
    def test_parse_page_propagates_http_error(self, get):
        get.return_value.raise_for_status.side_effect = requests.HTTPError("404")
        with self.assertRaises(requests.HTTPError):
            self.parser.parse_page("https://example.org/thread")

    @patch("src.parser.BeautifulSoup")
    def test_html_parser_fallback(self, soup):
        soup.side_effect = [FeatureNotFound(), BeautifulSoup(self.html, "html.parser")]
        self.assertEqual(self.parser.parse_html(self.html), self.expected)
        soup.assert_called_with(self.html, "html.parser")

    def test_empty_thread(self):
        self.assertEqual(self.parser.parse_html("<table></table>"), [])

    @patch("src.parser.requests.get")
    def test_save_and_refresh(self, get):
        get.return_value.content = self.html
        repo = DatabaseRepository(":memory:")
        self.addCleanup(repo.close)
        data = self.parser.parse_page("https://example.org/thread")
        self.parser.save_to_db(data, repo)
        data[0]["message"] = "Исправлено"
        self.parser.save_to_db(data, repo)
        self.assertEqual(repo.get_by_name("Аня"), [data[0]])
