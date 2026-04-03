from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):
    SEARCH_INPUT = (By.ID, "Search-In-Modal")
    SEARCH_BUTTON_FORE = (By.XPATH, "//button[@aria-label='Search']")
    SEARCH_BUTTON_BACK = (By.CSS_SELECTOR, "details-modal.header__search")

    def search_product(self, product_name):
        self.click(self.SEARCH_BUTTON_BACK)
        self.send_keys(self.SEARCH_INPUT, product_name)
        self.click(self.SEARCH_BUTTON_FORE)