from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest

@pytest.fixture()
def driver():
    chrome_driver = webdriver.Chrome()
    chrome_driver.maximize_window()
    yield chrome_driver

def test_search_item(driver):
    driver.get('http://testshop.qa-practice.com/shop/cart')
    wait = WebDriverWait(driver, 15)
    wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@data-bs-target="#o_search_modal"]'))).click()
    search_field = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@class="modal-content mt-5"]')))
    search_field.find_element(By.XPATH, '//*[@class="search-query form-control oe_search_box border-0 bg-light'
                                        ' border border-end-0 p-3"]').send_keys('Conference chair')
    chair_item = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@class="d-flex align-items-center'
                                                                        ' flex-wrap o_search_result_item"]')))
    chair_item.click()
    new_page = wait.until(EC.visibility_of_element_located((By.TAG_NAME, 'h1')))
    assert new_page.text == "Conference Chair"

def test_check_logo(driver):
    driver.get('http://testshop.qa-practice.com/shop/cart')
    wait = WebDriverWait(driver, 15)
    header = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@id="o_main_nav"]')))
    header.find_element(By.XPATH, '//*[@class="navbar-brand logo me-4"]').click()
    main_page = wait.until(EC.url_to_be('http://testshop.qa-practice.com/'))
    assert main_page == True

def test_check_desks(driver):
    driver.get('http://testshop.qa-practice.com/shop/cart')
    wait = WebDriverWait(driver, 15)
    drop_menu = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".nav-link.dropdown-toggle")))
    ActionChains(driver).move_to_element(drop_menu).perform()
    dropdown = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".dropdown-menu.show")))
    button = dropdown.find_element(By.LINK_TEXT, 'Desks')
    button.click()
    desks_page = wait.until(EC.url_to_be('http://testshop.qa-practice.com/shop/category/desks-1'))
    assert desks_page == True

def test_add_to_card_item_from_list(driver):
    driver.get('http://testshop.qa-practice.com/shop/category/desks-1')
    wait = WebDriverWait(driver, 15)
    wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@title="List"]'))).click()
    wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@class="btn btn-light o_wsale_apply_list active"]')))
    wait.until(EC.visibility_of_element_located((By.XPATH, '(//*[@class="btn btn-primary a-submit"])[1]'))).click()
    popup = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@class="modal-dialog modal-lg"]')))
    popup.find_element(By.XPATH, '//*[@class="btn btn-primary o_sale_product_configurator_edit"]').click()
    order = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@class="mb-4"]')))
    count = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.my_cart_quantity.badge:first-of-type')))
    assert order is not None
    assert count is not None

def test_add_to_card_ended_item(driver):
    driver.get('http://testshop.qa-practice.com/shop/category/desks-1')
    wait = WebDriverWait(driver, 15)
    wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@content="Customizable Desk"]'))).click()
    cus_desk = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@id="wrapwrap"]')))
    cus_desk.find_element(By.XPATH, '//*[@data-value_id="2"]').click()
    cus_desk.find_element(By.XPATH, '//*[@data-value_id="4"]').click()
    error_text = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@class="css_not_available_msg'
                                                                        ' alert alert-warning"]')))
    assert error_text.text == 'This combination does not exist.'

def test_add_to_cart_some_items(driver):
    driver.get('http://testshop.qa-practice.com/shop/category/desks-1')
    wait = WebDriverWait(driver, 15)
    wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@content="Customizable Desk"]'))).click()
    cus_desk = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@id="wrapwrap"]')))
    cus_desk.find_element(By.XPATH, '//*[@data-value_id="2"]').click()
    cus_desk.find_element(By.XPATH, '//*[@class="btn btn-link float_left js_add_cart_json"]').click()
    cus_desk.find_element(By.XPATH, '//*[@id="add_to_cart"]').click()
    add_cart_popup = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@class="modal-dialog modal-lg"]')))
    add_cart_popup.find_element(By.CSS_SELECTOR, '.btn.o_sale_product_configurator_edit').click()
    cart = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@class="row position-relative  mb32"]')))
    some_item = cart.find_element(By.XPATH, '//*[@value="2"]')
    assert some_item.get_attribute('value') == '2'

def test_check_cart_via_popup(driver):
    driver.get('http://testshop.qa-practice.com/shop/furn-9999-office-design-software-7?category=9')
    wait = WebDriverWait(driver, 15)
    item_card = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@class="col-lg-6 mt-md-4"]')))
    item_card.find_element(By.XPATH, '//*[@id="add_to_cart"]').click()
    alert = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@role="alert"]')))
    alert.find_element(By.XPATH, '//*[@class="w-100 btn btn-primary"]').click()
    add_item = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@id="cart_products"]')))
    assert add_item is not None

def test_remove_from_cart(driver):
    driver.get('http://testshop.qa-practice.com/shop/furn-9999-office-design-software-7?category=9')
    wait = WebDriverWait(driver, 15)
    item_card = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@class="col-lg-6 mt-md-4"]')))
    item_card.find_element(By.XPATH, '//*[@id="add_to_cart"]').click()
    alert = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@role="alert"]')))
    alert.find_element(By.XPATH, '//*[@class="w-100 btn btn-primary"]').click()
    add_item = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@id="cart_products"]')))
    add_item.find_element(By.XPATH, '//*[@title="Remove from cart"]').click()
    empty_cart = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.js_cart_lines.alert-info')))
    assert empty_cart.text == 'Your cart is empty!'

def test_change_item_via_search(driver):
    link = 'http://testshop.qa-practice.com/shop/furn-9999-office-design-software-7?category=9'
    driver.get(link)
    wait = WebDriverWait(driver, 15)
    search_field = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@data-search-type="products"]')))
    search_field.send_keys("Office")
    search_field.find_element(By.XPATH, '//*[@class="btn oe_search_button btn btn-light"]').click()
    page = wait.until(EC.visibility_of_element_located((By.XPATH, '//*[@class="container oe_website_sale pt-2"]')))
    page.find_element(By.XPATH, '(//*[@class="oe_product"])[3]').click()
    wait.until(EC.url_contains('office-chair'))
    assert driver.current_url != link
    assert 'office-chair' in driver.current_url
