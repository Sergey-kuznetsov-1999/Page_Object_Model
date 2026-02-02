from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
import pytest

@pytest.fixture()
def driver():
    chrome_options = ChromeOptions()
    chrome_options.add_argument("--headless")
    chrome_driver = webdriver.Chrome(options=chrome_options)
    chrome_driver.maximize_window()
    yield chrome_driver

