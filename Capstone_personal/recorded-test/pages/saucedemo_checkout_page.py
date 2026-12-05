# Page object for https://www.saucedemo.com/checkout-step-two.html, recorded with SpoorWright on 2026-12-02
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage, find_healed


class SaucedemoCheckoutPage(BasePage):
    # One class for one page of the site. Its locators are listed first, then one method for each thing the
    # recording did on this page. The test file calls these methods in the order they were recorded.
    URL = "https://www.saucedemo.com/checkout-step-two.html"

    # Locators: each one is a way to find an element, written once so a change is made in one place
    BACK_TO_PRODUCTS = (By.ID, "back-to-products")

    def take_screenshot(self):
        self.screenshot("swag_labs")

    def check_url(self):
        self.log.info("Page now: %s | %s", self.driver.current_url, self.driver.title)
        self.log.info("[57/95] check address /checkout-step-two.html")
        # Check that the address contains "/checkout-step-two.html"
        # It waits up to 10 seconds, because the page may still be arriving.
        WebDriverWait(self.driver, 10).until(EC.url_contains("/checkout-step-two.html"))

    def log_message(self):
        self.log.info("Opened Swag Labs")

    def take_screenshot_2(self):
        self.screenshot("saucedemo_checkout_page")

    def click_finish(self):
        self.log.info("[58/95] click finish")
        # Click the finish element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # A click can start a new page, so the next step may need to wait for it.
        # or Class name: btn_action
        # or Name: finish
        find_healed(self.driver, [(By.ID, "finish"), (By.CLASS_NAME, "btn_action")]).click()

    def check_text_of_h2_complete_header(self):
        self.log.info("[59/95] check text of h2.complete-header")
        # Check that the element (h2) found by CSS selector h2.complete-header shows "Thank you for your order!"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: //h2[@class='complete-header']
        # or Class name: complete-header
        assert "Thank you for your order!" in find_healed(self.driver, [(By.CSS_SELECTOR, "h2.complete-header"), (By.XPATH, "//h2[@class='complete-header']")], 10, "text", "Thank you for your order!").text

    def check_text_of_span_title(self):
        self.log.info("[60/95] check text of span.title")
        # Check that the element (span) found by CSS selector span.title shows "Checkout: Complete!"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//span)[2]
        # or Class name: title
        assert "Checkout: Complete!" in find_healed(self.driver, [(By.CSS_SELECTOR, "span.title"), (By.XPATH, "(//span)[2]")], 10, "text", "Checkout: Complete!").text

    def check_text_of_div_complete_text(self):
        self.log.info("[61/95] check text of div.complete-text")
        # Check that the element (div) found by CSS selector div.complete-text shows "Your order has been dispatched, and will arrive just as fast as the pony can get"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: //div[@class='complete-text']
        # or Class name: complete-text
        assert "Your order has been dispatched, and will arrive just as fast as the pony can get there!" in find_healed(self.driver, [(By.CSS_SELECTOR, "div.complete-text"), (By.XPATH, "//div[@class='complete-text']")], 10, "text", "Your order has been dispatched, and will arrive just as fast as the pony can get there!").text

    def check_text_of_back_to_products(self):
        self.log.info("[62/95] check text of back-to-products")
        # Check that the back-to-products element shows "Back Home"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or Name: back-to-products
        # or CSS selector: #back-to-products
        # not self-healing: no other locator that reached it alone uses a different attribute
        WebDriverWait(self.driver, 10, ignored_exceptions=(StaleElementReferenceException,)).until(
            lambda d: any("Back Home" in " ".join(e.text.split()) for e in d.find_elements(*self.BACK_TO_PRODUCTS))
        )

    def check_text_of_generate_pdf_order(self):
        self.log.info("[63/95] check text of generate-pdf-order")
        # Check that the generate-pdf-order element shows "Generate PDF order"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or Class name: generate-pdf-button
        # or Name: generate-pdf-order
        assert "Generate PDF order" in find_healed(self.driver, [(By.ID, "generate-pdf-order"), (By.CLASS_NAME, "generate-pdf-button")], 10, "text", "Generate PDF order").text
