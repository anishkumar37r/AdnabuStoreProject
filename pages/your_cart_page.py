from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class YourCartPage(BasePage):
    CART_ITEMS = (By.ID, "CartDrawer-Item-1")
    TOTAL_COST = (By.XPATH, "(//td[@headers='CartDrawer-ColumnTotal']//span)[1]")
    ADD_MORE = (By.NAME, "plus")
    QUANTITY = (By.CLASS_NAME, "quantity__input")

    def product_text(self):
        return self.get_text(self.CART_ITEMS)
    
    def add_more(self):
        old_total = self.get_text(self.TOTAL_COST)
        self.click(self.ADD_MORE)
        self.wait_for_text_change(self.TOTAL_COST, old_total)

    def quantity(self):
        value = self.get_attribute(self.QUANTITY, "value")
        return float(value.strip())

    def total_cost(self):
        price_text = self.get_text(self.TOTAL_COST)
        return float(price_text.replace("$", "").replace(",", "").strip())
        