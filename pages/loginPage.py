from configs.configs import TestData
from pages.basePage import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.homePage import HomePage

class LoginPage(BasePage):

    EMAIL = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    def __init__(self, driver):
        super().__init__(driver)
        driver.get(TestData.URL)

    def get_login_page_title(self):
        return self.get_title(TestData.TITLE)

    def login_check(self, username, password):
        self.do_sendkeys(self.EMAIL, username)
        self.do_sendkeys(self.PASSWORD, password)
        self.do_click(self.LOGIN_BUTTON)

        return HomePage(self.driver)
