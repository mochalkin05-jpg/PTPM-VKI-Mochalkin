import sqlite3
import unittest

from src.database import DatabaseRepository


class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.repo = DatabaseRepository(":memory:")
        self.addCleanup(self.repo.close)

    def test_add_accepts_exact_limits(self):
        self.assertTrue(self.repo.add(1, "я" * 256, "x" * 8096))
        self.assertEqual(len(self.repo.get_by_id(1)["message"]), 8096)

    def test_add_duplicate_preserves_original(self):
        self.repo.add(1, "A", "first")
        with self.assertRaises(sqlite3.IntegrityError):
            self.repo.add(1, "B", "second")
        self.assertEqual(self.repo.get_by_id(1)["message"], "first")

    def test_add_rejects_long_values(self):
        for name, message in [("x"*257, ""), ("", "я"*8097)]:
            with self.subTest(name=name), self.assertRaises(ValueError):
                self.repo.add(1, name, message)
        self.assertIsNone(self.repo.get_by_id(1))

    def test_add_checks_types(self):
        for args in [(True, "", ""), (1, None, ""), (1, "", 42)]:
            with self.subTest(args=args), self.assertRaises(TypeError):
                self.repo.add(*args)

    def test_get_by_id_returns_record(self):
        self.repo.add(1, "Аня", "текст")
        self.assertEqual(self.repo.get_by_id(1), {"id": 1, "name": "Аня", "message": "текст"})

    def test_get_by_id_missing(self):
        self.assertIsNone(self.repo.get_by_id(0))

    def test_get_by_id_rejects_overflow(self):
        with self.assertRaises(ValueError):
            self.repo.get_by_id(2**63)

    def test_get_by_name_exact_match(self):
        for key, name in [(3, "O'Neil"), (2, "Other"), (1, "O'Neil")]:
            self.repo.add(key, name, "text")
        self.assertEqual([r["id"] for r in self.repo.get_by_name("O'Neil")], [1, 3])

    def test_get_by_name_missing(self):
        self.assertEqual(self.repo.get_by_name("nobody"), [])

    def test_update_changes_only_message(self):
        self.repo.add(1, "A", "old")
        self.repo.update(1, "new")
        self.assertEqual(self.repo.get_by_id(1), {"id": 1, "name": "A", "message": "new"})

    def test_update_missing(self):
        with self.assertRaises(KeyError):
            self.repo.update(1, "text")

    def test_update_rejects_overlong_message(self):
        self.repo.add(1, "A", "old")
        with self.assertRaises(ValueError):
            self.repo.update(1, "x" * 8097)
        self.assertEqual(self.repo.get_by_id(1)["message"], "old")

    def test_delete_removes_row(self):
        self.repo.add(1, "A", "")
        self.repo.delete(1)
        self.assertIsNone(self.repo.get_by_id(1))

    def test_delete_missing(self):
        with self.assertRaises(KeyError):
            self.repo.delete(1)
