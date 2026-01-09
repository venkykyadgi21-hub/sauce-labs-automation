import pytest
from configs.configs import TestData
from pages.loginPage import LoginPage
from pages.homePage import HomePage
from test.test_base import TestBase

class TestHomePage(TestBase):

    def test_end_to_end_purchase(self):
        login = LoginPage(self.driver)
        login.login_check(TestData.USERNAME, TestData.PASSWORD)
    
    
        home = HomePage(self.driver)
        home.add_item_to_cart()
        home.go_to_cart()
        home.click_checkout()

        first_name, last_name, postal_code = home.fill_checkout_form()
        home.click_continue()
        home.click_finish()

    #assert "Checkout: Complete!" in driver.page_source
    #print(f"Order completed for: {first} {last}, Postal: {postal}")
