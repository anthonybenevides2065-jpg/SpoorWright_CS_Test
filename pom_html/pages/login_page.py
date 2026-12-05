from selenium.webdriver.common.by import By
from presentation.pages.base_page import BasePage

#  Access login page, send values from
class LoginPage(BasePage):
    USERNAME = (By.ID, 'user-name')
    PASSWORD = (By.ID, 'password')
    LOGIN_BUTTON = (By.ID, 'login-button')
    FLASH = (By.CSS_SELECTOR, "[data-test='error']")

    def load(self):
        self.driver.get(
            "https://www.saucedemo.com/"
        )
        return self

    def login(self, username, password):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def flash_message(self):
        return self.text_of(self.FLASH)
