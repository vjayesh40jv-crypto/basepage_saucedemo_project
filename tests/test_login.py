from pages.loginpage import LoginPage
from pages.cart_page import Cartpage
import time
def test(driver):

    page=LoginPage(driver)
    page.open(LoginPage.URL)
    time.sleep(2)
    page.login("standard_user","secret_sauce")
    time.sleep(3)
    assert driver.title=="Swag Labs"
    print(driver.title)
    print("Login Successful")

    cart = Cartpage(driver)
    cart.hit_out()
    time.sleep(3)
    cart.logout()
