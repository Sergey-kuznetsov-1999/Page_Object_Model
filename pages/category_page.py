from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CotegPage(BasePage):
    page_url = '/shop/furn-9999-office-design-software-7?category=9'

    card = (By.XPATH, '//*[@class="col-lg-6 mt-md-4"]')
    el_card = (By.XPATH, '//*[@id="add_to_cart"]')
    alert = (By.XPATH, '//*[@role="alert"]')
    cl_alert = (By.XPATH, '//*[@class="w-100 btn btn-primary"]')
    add_item = (By.XPATH, '//*[@id="cart_products"]')
    remove = (By.XPATH, '//*[@title="Remove from cart"]')
    empty = (By.CSS_SELECTOR, '.js_cart_lines.alert-info')
    search = (By.XPATH, '//*[@data-search-type="products"]')
    sear_butt = (By.XPATH, '//*[@class="btn oe_search_button btn btn-light"]')
    cont = (By.XPATH, '//*[@class="container oe_website_sale pt-2"]')
    prod = (By.XPATH, '(//*[@class="oe_product"])[3]')

    def card1(self):
        self.find_wait(self.card)
        self.click(self.el_card)

    def alert1(self):
        self.find_wait(self.alert)
        self.click(self.cl_alert)

    def add_item_check(self):
        assert self.find_wait(self.add_item)

    def remove_button(self):
        self.click(self.remove)

    def empty_cart(self):
        assert self.find_wait(self.empty).text == 'Your cart is empty!'

    def search_field(self, text):
        field = self.find_wait(self.search)
        field.send_keys(text)

    def search_button(self):
        self.click(self.sear_butt)

    def product(self):
        con = self.find_wait(self.cont)
        con.find_element(*self.prod).click()

    def url_checker(self, text):
        assert text in self.driver.current_url
