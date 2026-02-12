from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ItemPage(BasePage):
    page_url = '/shop/category/desks-1'
    sort_by_list = (By.XPATH, '//*[@title="List"]')
    active_sort_by_list = (By.XPATH, '//*[@class="btn btn-light o_wsale_apply_list active"]')
    cart_button_for_item = (By.XPATH, '(//*[@class="btn btn-primary a-submit"])[1]')
    add_to_cart_pop_up = (By.XPATH, '//*[@class="modal-dialog modal-lg"]')
    proceed_to_checkout_button = (By.XPATH, '//*[@class="btn btn-primary o_sale_product_configurator_edit"]')
    order_overview_tab = (By.XPATH, '//*[@class="mb-4"]')
    counter_for_cart = (By.CSS_SELECTOR, '.my_cart_quantity.badge:first-of-type')
    customizable_desk_card = (By.XPATH, '//*[@content="Customizable Desk"]')
    cus_desk = (By.XPATH, '//*[@id="wrapwrap"]')
    legs_for_desk = (By.XPATH, '//*[@data-value_id="2"]')
    color_for_desk = (By.XPATH, '//*[@data-value_id="4"]')
    error_text = (By.XPATH, '//*[@class="css_not_available_msg alert alert-warning"]')
    add_cart_button = (By.XPATH, '//*[@id="add_to_cart"]')

    def sort_by_title_list_select(self):
        self.click(self.sort_by_list)

    def active_list_sorting_check(self):
        self.find_wait(self.active_sort_by_list)

    def cart_button_for_item_desk_click(self):
        self.click(self.cart_button_for_item)

    def add_product_to_cart(self):
        self.find_wait(self.add_to_cart_pop_up)
        self.click(self.proceed_to_checkout_button)

    def order_overview_tab_view(self):
        return self.find_wait(self.order_overview_tab)

    def cart_counter(self):
        return self.find_wait(self.counter_for_cart)

    def customizable_desk_card_select(self):
        self.click(self.customizable_desk_card)

    def select_legs_for_desk(self):
        wrap = self.find_wait(self.cus_desk)
        wrap.find_element(*self.legs_for_desk).click()

    def select_color_for_desk(self):
        wrap = self.find_wait(self.cus_desk)
        wrap.find_element(*self.color_for_desk).click()

    def error_texts(self):
        return self.find_wait(self.error_text).text

    def button_add_cart_check(self):
        return self.find_wait(self.add_cart_button)

    def should_item_in_cart(self):
        assert self.order_overview_tab_view() is not None
        assert self.cart_counter() is not None

    def check_error_text(self, text):
        assert self.error_texts() == text
