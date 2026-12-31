from pages.cart_page import Cartpage
import time


def test_add_to_cart(logged_in_driver):
    cart = Cartpage(logged_in_driver)
    time.sleep(2)
    cart.add_bag()
    cart.add_shirt()
    cart.add_light()
    time.sleep(2)
    assert cart.cart_count() == "3"