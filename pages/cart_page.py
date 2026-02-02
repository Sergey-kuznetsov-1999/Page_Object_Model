from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    page_url = '/shop/cart'
    search_modal = (By.XPATH, '//*[@data-bs-target="#o_search_modal"]')
    input_search_field = (By.XPATH, '//*[@class="search-query form-control oe_search_box border-0 bg-light'
                                        ' border border-end-0 p-3"]')
    chair_item = (By.XPATH, '//*[@class="d-flex align-items-center flex-wrap o_search_result_item"]')
    new_page_chair = (By.TAG_NAME, 'h1')
    header_logo = (By.XPATH, '//*[@class="navbar-brand logo me-4"]')
    drop_menu = (By.CSS_SELECTOR, ".nav-link.dropdown-toggle")
    but_text = (By.LINK_TEXT, 'Desks')

    def search_modal1(self):
        self.click(self.search_modal)

    def input_search(self, text):
        field = self.find_wait(self.input_search_field)
        field.send_keys(text)

    def chair_item1(self):
        self.click(self.chair_item)

    def new_page_chair1(self):
        return self.find_wait(self.new_page_chair).text

    def head_logo(self):
        self.click(self.header_logo)

    def drop_menu1(self):
        self.hover(self.drop_menu)

    def button_text(self):
        self.click(self.but_text)



