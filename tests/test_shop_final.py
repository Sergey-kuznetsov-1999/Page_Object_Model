from pages.cart_page import CartPage
from pages.item_page import ItemPage
from pages.category_page import CotegPage



def test_search_item(driver):
    cart = CartPage(driver)
    cart.open_page()
    cart.search_modal1()
    cart.input_search("Conference chair")
    cart.chair_item1()
    title = cart.new_page_chair1()
    assert title == "Conference Chair"

def test_check_logo(driver):
    cart = CartPage(driver)
    cart.open_page()
    cart.head_logo()
    assert driver.current_url == 'http://testshop.qa-practice.com/'

def test_check_desks(driver):
    cart = CartPage(driver)
    cart.open_page()
    cart.drop_menu1()
    cart.button_text()
    assert driver.current_url == 'http://testshop.qa-practice.com/shop/category/desks-1'

def test_add_to_card_item_from_list(driver):
    item = ItemPage(driver)
    item.open_page()
    item.titl_list()
    item.active_list()
    item.a_submit()
    item.product_cotegory()
    assert item.order1() is not None
    assert item.counter() is not None

def test_add_to_card_ended_item(driver):
    item = ItemPage(driver)
    item.open_page()
    item.con_cust()
    item.value1()
    item.value2()
    assert item.error_texts() == 'This combination does not exist.'

def test_add_to_cart_some_items(driver):
    item = ItemPage(driver)
    item.open_page()
    item.con_cust()
    item.value1()

def test_check_cart_via_popup(driver):
    coteg = CotegPage(driver)
    coteg.open_page()
    coteg.card1()
    coteg.alert1()
    assert coteg.add_item_check()

def test_remove_from_cart(driver):
    coteg = CotegPage(driver)
    coteg.open_page()
    coteg.card1()
    coteg.alert1()
    coteg.add_item_check()
    coteg.remove_button()
    assert coteg.empty_cart() == 'Your cart is empty!'

def test_change_item_via_search(driver):
    coteg = CotegPage(driver)
    coteg.open_page()
    coteg.search_field("Office")
    coteg.search_button()
    coteg.product()
    assert 'office-chair' in driver.current_url








