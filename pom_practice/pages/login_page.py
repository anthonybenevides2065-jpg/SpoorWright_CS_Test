

from selenium.webdriver.common.by import By
from presentation.pages.base_page import BasePage

#  Access login page, send values from
class LoginPage(BasePage):
    EMAIL = (By.ID, 'e-mail')
    PASSWORD = (By.ID, 'password')
    LOGIN_BUTTON = (By.ID, 'loginBtn')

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




    driver.get("https://shop.qaautomationlabs.com/?utm_source=chatgpt.com")

    # or CSS selector: #email
    # or XPath: //*[@id='email']
    driver.find_element(By.ID, "email").click()

    # or CSS selector: #email
    # or XPath: //*[@id='email']
    driver.find_element(By.ID, "email").send_keys("demo@demo.com")

    # or CSS selector: #password
    # or XPath: //*[@id='password']
    driver.find_element(By.ID, "password").click()

    # or CSS selector: #password
    # or XPath: //*[@id='password']
    # Password blocked for security, please update manually or refer README.txt
    driver.find_element(By.ID, "password").send_keys("demo")

    # or CSS selector: #loginBtn
    # or XPath: //*[@id='loginBtn']
    driver.find_element(By.ID, "loginBtn").click()