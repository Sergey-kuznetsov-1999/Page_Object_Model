from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
import pytest
from pages.cart_page import CartPage
from pages.item_page import ItemPage
from pages.category_page import CotegPage


@pytest.fixture()
def driver():
    chrome_options = ChromeOptions()
    chrome_options.add_argument("--headless")
    chrome_driver = webdriver.Chrome(options=chrome_options)
    chrome_driver.maximize_window()
    yield chrome_driver


@pytest.fixture()
def cart_page(driver):
    return CartPage(driver)


@pytest.fixture()
def item_page(driver):
    return ItemPage(driver)


@pytest.fixture()
def category_page(driver):
    return CotegPage(driver)
