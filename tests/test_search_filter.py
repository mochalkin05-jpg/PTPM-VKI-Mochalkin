import os
import unittest

from selenium import webdriver

from src.pages.search_filter import SearchFilterPage


class SearchFilterTests(unittest.TestCase):
    def setUp(self):
        options = webdriver.ChromeOptions()
        if os.environ.get("HEADLESS") == "1":
            options.add_argument("--headless=new")
        self.driver = webdriver.Chrome(options=options)
        try:
            self.page = SearchFilterPage(self.driver)
            self.page.open()
        except BaseException:
            self.driver.quit()
            raise

    def tearDown(self):
        self.driver.quit()

    def test_payee_finds_both_internet_bills(self):
        self.page.filter_payee("InternetBill")
        self.assertEqual(self.page.payees(), ["InternetBill", "InternetBill"])

    def test_one_letter_payee_is_case_insensitive(self):
        self.page.filter_payee("h")
        self.assertEqual(self.page.payees(), ["HouseRent"])

    def test_both_accounts(self):
        for account, expected in (("Cash", ["HouseRent", "InternetBill", "PowerBill"]),
                                  ("Bank Savings", ["InternetBill", "Salary"])):
            with self.subTest(account=account):
                self.page.select_account(account)
                self.assertEqual(self.page.payees(), expected)

    def test_both_transaction_types(self):
        for label, expected in (("INCOME", ["Salary"]),
                                ("EXPENDITURE", ["HouseRent", "InternetBill", "InternetBill", "PowerBill"])):
            with self.subTest(label=label):
                self.page.select_type(label)
                self.assertEqual(self.page.payees(), expected)

    def test_filters_intersect(self):
        self.page.filter_payee("bill")
        self.page.select_account("Bank Savings")
        self.page.select_type("EXPENDITURE")
        self.assertEqual(self.page.payees(), ["InternetBill"])

    def test_unknown_payee_has_no_results(self):
        self.page.filter_payee("РќРµС‚ С‚Р°РєРѕРіРѕ РїРѕР»СѓС‡Р°С‚РµР»СЏ")
        self.assertEqual(self.page.payees(), [])

    def test_expenditure_filter_ignores_case(self):
        self.page.filter_expenditure("BiLL")
        self.assertEqual(self.page.payees(), ["InternetBill", "InternetBill", "PowerBill"])

    def test_expenditure_filter_excludes_income(self):
        self.page.filter_expenditure("Salary")
        self.assertEqual(self.page.payees(), [])

    def test_reset_restores_all_transactions(self):
        self.page.filter_payee("net")
        self.page.filter_expenditure("bill")
        self.page.select_account("Bank Savings")
        self.page.select_type("EXPENDITURE")
        self.assertEqual(self.page.payees(), ["InternetBill"])
        self.page.reset()
        self.assertEqual(self.page.payees(),
                         ["HouseRent", "InternetBill", "InternetBill", "Salary", "PowerBill"])
