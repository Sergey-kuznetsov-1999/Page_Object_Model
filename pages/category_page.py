from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CotegPage(BasePage):
    page_url = '/shop/furn-9999-office-design-software-7?category=9'

    card_tab = (By.XPATH, '//*[@class="col-lg-6 mt-md-4"]')
    add_to_cart_button = (By.XPATH, '//*[@id="add_to_cart"]')
    alert = (By.XPATH, '//*[@role="alert"]')
    view_cart_button = (By.XPATH, '//*[@class="w-100 btn btn-primary"]')
    added_item = (By.XPATH, '//*[@id="cart_products"]')
    remove_button = (By.XPATH, '//*[@title="Remove from cart"]')
    empty_cart = (By.CSS_SELECTOR, '.js_cart_lines.alert-info')
    search_field = (By.XPATH, '//*[@data-search-type="products"]')
    search_button = (By.XPATH, '//*[@class="btn oe_search_button btn btn-light"]')
    new_page = (By.XPATH, '//*[@class="container oe_website_sale pt-2"]')
    three_element = (By.XPATH, '(//*[@class="oe_product"])[3]')

    def add_item_to_cart(self):
        self.find_wait(self.card_tab)
        self.click(self.add_to_cart_button)

    def click_the_view_cart_button(self):
        self.find_wait(self.alert)
        self.click(self.view_cart_button)

    def check_added_item(self):
        assert self.find_wait(self.added_item)

    def click_remove_button(self):
        self.click(self.remove_button)

    def check_empty_cart(self, text):
        assert self.find_wait(self.empty_cart).text == text

    def enter_text_to_search_field(self, text):
        field = self.find_wait(self.search_field)
        field.send_keys(text)

    def click_search_button(self):
        self.click(self.search_button)

    def select_third_element(self):
        con = self.find_wait(self.new_page)
        con.find_element(*self.three_element).click()

    def check_text_for_url(self, text):
        assert text in self.driver.current_url
