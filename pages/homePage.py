from configs.configs import TestData
from pages.basePage import BasePage
from selenium.webdriver.common.by import By
from faker import Faker

fake = Faker()

class HomePage(BasePage):

    Add_TO_CART = (By.ID, "add-to-cart-sauce-labs-backpack")
    Shopping_Cart = (By.XPATH, "//a[@class='shopping_cart_link']")
    Checkout = (By.ID, "checkout")
    First_Name = (By.ID, "first-name")
    Last_Name = (By.ID, "last-name")
    Postal_Code = (By.ID, "postal-code")
    Continue_Button = (By.ID, "continue")
    Finish_Button = (By.ID, "finish")

    def __init__(self, driver):
        super().__init__(driver)


    def add_item_to_cart(self):
        self.do_click(self.Add_TO_CART)

    def go_to_cart(self):
        self.do_click(self.Shopping_Cart)

    def click_checkout(self):
        self.do_click(self.Checkout)

    def fill_checkout_form(self):
        first_name = fake.first_name()
        last_name = fake.last_name()
        postal_code = fake.postcode()

        self.do_sendkeys(self.First_Name, first_name)
        self.do_sendkeys(self.Last_Name, last_name)
        self.do_sendkeys(self.Postal_Code, postal_code)

        return first_name, last_name, postal_code
    
    def click_continue(self):
        self.do_click(self.Continue_Button)

    def click_finish(self):
        self.do_click(self.Finish_Button)


