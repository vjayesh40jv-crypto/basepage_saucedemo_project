from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.basepage import BasePage
class Cartpage(BasePage):
    bag=(By.ID,"add-to-cart-sauce-labs-backpack")
    shirt=(By.ID,"add-to-cart-sauce-labs-bolt-t-shirt")
    light=(By.ID,"add-to-cart-sauce-labs-bike-light")
    out=(By.ID,"react-burger-menu-btn")
    log=(By.ID,"logout_sidebar_link")
    badge = (By.CLASS_NAME, "shopping_cart_badge")

    def cart_count(self):
        return self.get_text(self.badge)
    def add_bag(self):
        self.click(self.bag)
    def add_shirt(self):
        self.click(self.shirt)
    def add_light(self):
        self.click(self.light)
    def hit_out(self):
        self.click(self.out)
    def logout(self):
        self.click(self.log)




