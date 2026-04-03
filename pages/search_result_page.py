from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class SearchResultPage(BasePage):
    FIRST_PRODUCT = (By.XPATH, "(//div[@class='card-information'])[1]/../../preceding-sibling::div/../..")
    
    def select_first_product(self):
        first_product = self.get_element(self.FIRST_PRODUCT)
        first_product.click() 