from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    PASSWORD_INPUT = (By.ID, "password")
    ENTER_BUTTON = (By.XPATH, "//button[@type='submit']")
    STORE_TEXT = (By.XPATH, "//b[text()='adnabu-store']")

    def login(self, password):
        self.send_keys(self.PASSWORD_INPUT, password)
        self.click(self.ENTER_BUTTON)

    def store_text(self):
        return self.get_text(self.STORE_TEXT)