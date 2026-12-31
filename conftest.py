from selenium import webdriver
import pytest
@pytest.fixture
def driver():
    print("Test starts....")
    driver=webdriver.Chrome()
    driver.maximize_window()
    yield driver
    print("Test finished....")
    driver.quit()
from pages.loginpage import LoginPage

@pytest.fixture
def logged_in_driver(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    return driver