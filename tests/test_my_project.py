import unittest

from src.my_project import is_valid_email


class RegistrationEmailTests(unittest.TestCase):
    def test_accept_simple(self):
        self.assertTrue(is_valid_email("a@b.co"))

    def test_accept_subdomains(self):
        self.assertTrue(is_valid_email("u@a.b.net"))

    def test_accept_plus(self):
        self.assertTrue(is_valid_email("a+b@cd.io"))

    def test_accept_dot(self):
        self.assertTrue(is_valid_email("a.b@x.io"))

    def test_accept_hyphen(self):
        self.assertTrue(is_valid_email("a-b@x-y.ru"))

    def test_accept_underscore(self):
        self.assertTrue(is_valid_email("a_b@x.ru"))

    def test_accept_digits(self):
        self.assertTrue(is_valid_email("123@123.com"))

    def test_accept_uppercase(self):
        self.assertTrue(is_valid_email("U@X.RU"))

    def test_reject_empty(self):
        self.assertFalse(is_valid_email(""))

    def test_reject_missing_at(self):
        self.assertFalse(is_valid_email("abc.ru"))

    def test_reject_two_at(self):
        self.assertFalse(is_valid_email("a@@b.io"))

    def test_reject_missing_local(self):
        self.assertFalse(is_valid_email("@b.io"))

    def test_reject_missing_domain(self):
        self.assertFalse(is_valid_email("a@"))

    def test_reject_empty_label(self):
        self.assertFalse(is_valid_email("a@b..ru"))

    def test_reject_leading_hyphen(self):
        self.assertFalse(is_valid_email("a@-b.ru"))

    def test_reject_trailing_hyphen(self):
        self.assertFalse(is_valid_email("a@b-.ru"))

    def test_reject_final_dot(self):
        self.assertFalse(is_valid_email("a@b.ru."))

    def test_reject_single_label(self):
        self.assertFalse(is_valid_email("a@localhost"))

    def test_reject_space(self):
        self.assertFalse(is_valid_email("a b@x.io"))

    def test_reject_domain_underscore(self):
        self.assertFalse(is_valid_email("a@x_y.ru"))

    def test_reject_leading_local_dot(self):
        self.assertFalse(is_valid_email(".a@b.ru"))

    def test_reject_repeated_local_dot(self):
        self.assertFalse(is_valid_email("a..b@x.ru"))

    def test_reject_trailing_local_dot(self):
        self.assertFalse(is_valid_email("a.@x.ru"))

    def test_reject_none(self):
        self.assertFalse(is_valid_email(None))
