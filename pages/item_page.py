from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ItemPage(BasePage):
    page_url = '/shop/category/desks-1'
    ti_list = (By.XPATH, '//*[@title="List"]')
    act_list = (By.XPATH, '//*[@class="btn btn-light o_wsale_apply_list active"]')
    a_subm = (By.XPATH, '(//*[@class="btn btn-primary a-submit"])[1]')
    pop_up = (By.XPATH, '//*[@class="modal-dialog modal-lg"]')
    prod_coteg = (By.XPATH, '//*[@class="btn btn-primary o_sale_product_configurator_edit"]')
    order = (By.XPATH, '//*[@class="mb-4"]')
    count = (By.CSS_SELECTOR, '.my_cart_quantity.badge:first-of-type')
    con_cus = (By.XPATH, '//*[@content="Customizable Desk"]')
    cus_desk = (By.XPATH, '//*[@id="wrapwrap"]')
    value_1 = (By.XPATH, '//*[@data-value_id="2"]')
    value_2 = (By.XPATH, '//*[@data-value_id="4"]')
    error_text = (By.XPATH, '//*[@class="css_not_available_msg alert alert-warning"]')
    add_cart_but = (By.XPATH, '//*[@class="btn btn-link float_left js_add_cart_json"]')

    def titl_list(self):
        self.click(self.ti_list)

    def active_list(self):
        self.find_wait(self.act_list)

    def a_submit(self):
        self.click(self.a_subm)

    def product_cotegory(self):
        self.find_wait(self.pop_up)
        self.click(self.prod_coteg)

    def order1(self):
        return self.find_wait(self.order)

    def counter(self):
        return self.find_wait(self.count)

    def con_cust(self):
        self.click(self.con_cus)

    def value1(self):
        wrap = self.find_wait(self.cus_desk)
        wrap.find_element(*self.value_1).click()

    def value2(self):
        wrap = self.find_wait(self.cus_desk)
        wrap.find_element(*self.value_2).click()

    def error_texts(self):
        return self.find_wait(self.error_text).text

    def add_cart(self):
        self.click(self.add_cart_but)

    def should_item_in_cart(self):
        assert self.order1() is not None
        assert self.counter() is not None

    def checker_error(self):
        assert self.error_texts() == 'This combination does not exist.'
