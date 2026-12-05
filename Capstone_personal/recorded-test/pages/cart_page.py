# Page object for https://www.saucedemo.com/cart.html, recorded with SpoorWright on 2026-12-02
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage, find_healed


class CartPage(BasePage):
    # One class for one page of the site. Its locators are listed first, then one method for each thing the
    # recording did on this page. The test file calls these methods in the order they were recorded.
    URL = "https://www.saucedemo.com/cart.html"

    # Locators: each one is a way to find an element, written once so a change is made in one place
    REMOVE_SAUCE_LABS_BIKE_LIGHT = (By.ID, "remove-sauce-labs-bike-light")

    def take_screenshot(self):
        self.screenshot("swag_labs")

    def check_url(self):
        self.log.info("Page now: %s | %s", self.driver.current_url, self.driver.title)
        self.log.info("[33/95] check address /cart.html")
        # Check that the address contains "/cart.html"
        # It waits up to 10 seconds, because the page may still be arriving.
        WebDriverWait(self.driver, 10).until(EC.url_contains("/cart.html"))

    def log_message(self):
        self.log.info("Opened Swag Labs")

    def take_screenshot_2(self):
        self.screenshot("cart_page")

    def click_remove_sauce_labs_bike_light(self):
        self.log.info("[34/95] click remove-sauce-labs-bike-light")
        # Click the remove-sauce-labs-bike-light element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # A click can start a new page, so the next step may need to wait for it.
        # or Name: remove-sauce-labs-bike-light
        # or CSS selector: #remove-sauce-labs-bike-light
        # not self-healing: no other locator that reached it alone uses a different attribute
        self.driver.find_element(*self.REMOVE_SAUCE_LABS_BIKE_LIGHT).click()

    def click_checkout(self):
        self.log.info("[35/95] click checkout")
        # Click the checkout element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # A click can start a new page, so the next step may need to wait for it.
        # or Class name: btn_action
        # or Name: checkout
        find_healed(self.driver, [(By.ID, "checkout"), (By.CLASS_NAME, "btn_action")]).click()

    def check_text_of_span_title(self):
        self.log.info("[36/95] check text of span.title")
        # Check that the element (span) found by CSS selector span.title shows "Checkout: Your Information"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//span)[3]
        # or Class name: title
        assert "Checkout: Your Information" in find_healed(self.driver, [(By.CSS_SELECTOR, "span.title"), (By.XPATH, "(//span)[3]")], 10, "text", "Checkout: Your Information").text

    def check_text_of_cancel(self):
        self.log.info("[37/95] check text of cancel")
        # Check that the cancel element shows "Cancel"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or Class name: btn_secondary
        # or Name: cancel
        assert "Cancel" in find_healed(self.driver, [(By.ID, "cancel"), (By.CLASS_NAME, "btn_secondary")], 10, "text", "Cancel").text
