from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait


class SearchFilterPage:
    URL = "https://www.globalsqa.com/angularJs-protractor/SearchFilter/"
    _payee = (By.ID, "input1")
    _account = (By.ID, "input2")
    _type = (By.ID, "input3")
    _expenditure = (By.ID, "input4")
    _rows = (By.CSS_SELECTOR, "tbody tr")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)
        WebDriverWait(self.driver, 20).until(
            lambda driver: "HouseRent" in self.payees(),
            "AngularJS не вывел учебные транзакции",
        )

    def _enter(self, locator, value):
        field = self.driver.find_element(*locator)
        field.clear()
        if value:
            field.send_keys(value)

    def filter_payee(self, value):
        self._enter(self._payee, value)

    def filter_expenditure(self, value):
        self._enter(self._expenditure, value)

    def select_account(self, label):
        Select(self.driver.find_element(*self._account)).select_by_visible_text(label)

    def select_type(self, label):
        Select(self.driver.find_element(*self._type)).select_by_visible_text(label)

    def reset(self):
        self.filter_payee("")
        self.filter_expenditure("")
        self.select_account("All Accounts")
        self.select_type("All Types")

    def payees(self):
        return [row.find_elements(By.TAG_NAME, "td")[3].text
                for row in self.driver.find_elements(*self._rows)]
