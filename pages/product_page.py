from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ProductPage(BasePage):
    ADD_TO_CART_BUTTON = (By.NAME, "add")
    UNIT_COST = (By.XPATH, "//div[@class='product__title']/following-sibling::div[1]//div[@class='price__regular']/span[2]")

    def add_to_cart(self):
        self.click(self.ADD_TO_CART_BUTTON)

    def unit_cost(self):
        price_text = self.get_text(self.UNIT_COST)
        return float(price_text.replace("$", "").replace(",", "").strip())