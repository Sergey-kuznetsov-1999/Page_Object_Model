def test_search_item(cart_page):
    cart_page.open_page()
    cart_page.search_modal1()
    cart_page.input_search("Conference chair")
    cart_page.first_el_page()
    cart_page.should_have_header("Conference Chair")


def test_check_logo(cart_page, driver):
    cart_page.open_page()
    cart_page.head_logo()
    cart_page.current_urls("/")


def test_check_desks(cart_page, driver):
    cart_page.open_page()
    cart_page.drop_menu1()
    cart_page.button_desks()
    cart_page.current_urls("/shop/category/desks-1")


def test_add_to_card_item_from_list(item_page):
    item_page.open_page()
    item_page.titl_list()
    item_page.active_list()
    item_page.a_submit()
    item_page.product_cotegory()
    item_page.should_item_in_cart()


def test_add_to_card_ended_item(item_page):
    item_page.open_page()
    item_page.con_cust()
    item_page.value1()
    item_page.value2()
    item_page.checker_error()


def test_add_to_cart_some_items(item_page):
    item_page.open_page()
    item_page.con_cust()
    item_page.value1()


def test_check_cart_via_popup(category_page):
    category_page.open_page()
    category_page.card1()
    category_page.alert1()
    category_page.add_item_check()


def test_remove_from_cart(category_page):
    category_page.open_page()
    category_page.card1()
    category_page.alert1()
    category_page.add_item_check()
    category_page.remove_button()
    category_page.empty_cart()


def test_change_item_via_search(category_page, driver):
    category_page.open_page()
    category_page.search_field("Office")
    category_page.search_button()
    category_page.product()
    category_page.url_checker('office-chair')
