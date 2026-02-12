from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    page_url = '/shop/cart'
    search_button = (By.XPATH, '//*[@data-bs-target="#o_search_modal"]')
    input_search_field = (By.XPATH, '//*[@class="search-query form-control oe_search_box border-0 bg-light'
                                    ' border border-end-0 p-3"]')
    first_element = (By.XPATH, '//*[@class="d-flex align-items-center flex-wrap o_search_result_item"]')
    head_page = (By.TAG_NAME, 'h1')
    header_logo = (By.XPATH, '//*[@class="navbar-brand logo me-4"]')
    dropdown_menu = (By.CSS_SELECTOR, ".nav-link.dropdown-toggle")
    desks_button = (By.LINK_TEXT, 'Desks')

    def button_search(self):
        self.click(self.search_button)

    def input_search(self, text):
        field = self.find_wait(self.input_search_field)
        field.send_keys(text)

    def first_element_select(self):
        self.click(self.first_element)

    def header_page(self):
        return self.find_wait(self.head_page).text

    def head_logo_click(self):
        self.click(self.header_logo)

    def menu_dropdown_hover(self):
        self.hover(self.dropdown_menu)

    def button_desks_click(self):
        self.click(self.desks_button)

    def should_have_header(self, expected_title):
        title = self.header_page()
        assert title == expected_title
