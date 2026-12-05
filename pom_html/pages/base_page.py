from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.common.by import By

class BasePage:
# initialize the browser driver and 10 sec explicit wait
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # open a website using url
    def open(self, url):
        self.driver.get(url)

    # waits until an element is clickable
    def click(self, locator):
        self.wait.until(
            EC.element_to_be_clickable(locator)
        ).click()

    # waits for an element, clears existing text and enters new text
    def type(self, locator, text):
        el = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        el.clear()
        el.send_keys(text)

    # reads and returns the visible text of an element
    def text_of(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        ).text