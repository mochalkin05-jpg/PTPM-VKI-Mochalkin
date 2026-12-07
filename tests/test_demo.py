from contextlib import closing, redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from requests import Timeout

from main import main
from src.database import DatabaseRepository


class OfflineDemoTests(unittest.TestCase):
    @patch("src.parser.requests.get", side_effect=Timeout("истекло время ожидания"))
    def test_timeout_saves_fixture_to_disk(self, get):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "forum.db"
            output = StringIO()
            with redirect_stdout(output):
                main(path)
            self.assertIn("Timeout", output.getvalue())
            self.assertIn("локальный слепок", output.getvalue())
            with closing(DatabaseRepository(path)) as repo:
                self.assertEqual(repo.get_by_id(42)["name"], "Аня")
                self.assertEqual(repo.get_by_id(43)["message"], "Reply")
