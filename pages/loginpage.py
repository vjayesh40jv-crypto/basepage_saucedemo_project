from selenium.webdriver.common.by import By
from pages.basepage import BasePage
class LoginPage(BasePage):
    URL="https://www.saucedemo.com/"
    USERNAME=(By.ID,"user-name")
    PASSWORD=(By.ID,"password")
    SUBMIT_BTN=(By.ID,"login-button")
    def login(self,USERNAME,PASSWORD):
        self.driver.get(self.URL)
        self.type(self.USERNAME,USERNAME)
        self.type(self.PASSWORD,PASSWORD)
        self.click(self.SUBMIT_BTN)
