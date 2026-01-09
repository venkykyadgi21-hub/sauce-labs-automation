import pytest

from configs.configs import TestData
from pages.loginPage import LoginPage
from test.test_base import TestBase


class TestLogin(TestBase):

    def test_login_func(self):
        self.loginpage = LoginPage(self.driver)
        self.loginpage.login_check(TestData.USERNAME, TestData.PASSWORD)

        title = self.loginpage.get_login_page_title()
        print("Page title after login:", title)

        assert title == TestData.TITLE, "Login failed: incorrect page title"

        
       
        
    