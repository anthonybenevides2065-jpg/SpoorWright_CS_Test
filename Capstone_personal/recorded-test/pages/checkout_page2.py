# Page object for https://www.saucedemo.com/checkout-complete.html, recorded with SpoorWright on 2026-12-02
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage, find_healed


class CheckoutPage2(BasePage):
    # One class for one page of the site. Its locators are listed first, then one method for each thing the
    # recording did on this page. The test file calls these methods in the order they were recorded.
    URL = "https://www.saucedemo.com/checkout-complete.html"

    # Locators: each one is a way to find an element, written once so a change is made in one place
    ROOT = (By.ID, "root")
    BACK_TO_PRODUCTS = (By.ID, "back-to-products")
    ADD_TO_CART_SAUCE_LABS_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")

    def take_screenshot(self):
        self.screenshot("swag_labs")

    def check_url(self):
        self.log.info("Page now: %s | %s", self.driver.current_url, self.driver.title)
        self.log.info("[64/95] check address /checkout-complete.html")
        # Check that the address contains "/checkout-complete.html"
        # It waits up to 10 seconds, because the page may still be arriving.
        WebDriverWait(self.driver, 10).until(EC.url_contains("/checkout-complete.html"))

    def log_message(self):
        self.log.info("Opened Swag Labs")

    def take_screenshot_2(self):
        self.screenshot("checkout_page2")

    def mouse_over_root(self):
        self.log.info("[65/95] mouse over root")
        ActionChains(self.driver).move_to_element(self.driver.find_element(*self.ROOT)).perform()

    def click_generate_pdf_order(self):
        self.log.info("[66/95] click generate-pdf-order")
        # Click the generate-pdf-order element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # It waits for the element, because it took 0.2 seconds to show up while recording.
        # A click can start a new page, so the next step may need to wait for it.
        # or Class name: generate-pdf-button
        # or Name: generate-pdf-order
        find_healed(self.driver, [(By.ID, "generate-pdf-order"), (By.CLASS_NAME, "generate-pdf-button")], 10, "clickable").click()

    def click_back_to_products(self):
        self.log.info("[67/95] click back-to-products")
        # Click the back-to-products element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # A click can start a new page, so the next step may need to wait for it.
        # or Name: back-to-products
        # or CSS selector: #back-to-products
        # not self-healing: no other locator that reached it alone uses a different attribute
        self.driver.find_element(*self.BACK_TO_PRODUCTS).click()

    def check_text_of_span_title(self):
        self.log.info("[68/95] check text of span.title")
        # Check that the element (span) found by CSS selector span.title shows "Products"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//span)[2]
        # or Class name: title
        assert "Products" in find_healed(self.driver, [(By.CSS_SELECTOR, "span.title"), (By.XPATH, "(//span)[2]")], 10, "text", "Products").text

    def check_text_of_span_active_option(self):
        self.log.info("[69/95] check text of span.active_option")
        # Check that the element (span) found by CSS selector span.active_option shows "Name (A to Z)"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//span)[4]
        # or Class name: active_option
        assert "Name (A to Z)" in find_healed(self.driver, [(By.CSS_SELECTOR, "span.active_option"), (By.XPATH, "(//span)[4]")], 10, "text", "Name (A to Z)").text

    def check_text_of_div_inventory_item_name(self):
        self.log.info("[70/95] check text of #item_4_title_link > div.inventory_item_name")
        # Check that the element (div) found by CSS selector #item_4_title_link > div.inventory_item_name shows "Sauce Labs Backpack"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='inventory_item_name '])[1]
        assert "Sauce Labs Backpack" in find_healed(self.driver, [(By.CSS_SELECTOR, "#item_4_title_link > div.inventory_item_name"), (By.XPATH, "(//div[@class='inventory_item_name '])[1]")], 10, "text", "Sauce Labs Backpack").text

    def check_text_of_add_to_cart_sauce_labs_backpack(self):
        self.log.info("[71/95] check text of add-to-cart-sauce-labs-backpack")
        # Check that the add-to-cart-sauce-labs-backpack element shows "Add to cart"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or Name: add-to-cart-sauce-labs-backpack
        # or CSS selector: #add-to-cart-sauce-labs-backpack
        # not self-healing: no other locator that reached it alone uses a different attribute
        WebDriverWait(self.driver, 10, ignored_exceptions=(StaleElementReferenceException,)).until(
            lambda d: any("Add to cart" in " ".join(e.text.split()) for e in d.find_elements(*self.ADD_TO_CART_SAUCE_LABS_BACKPACK))
        )

    def check_text_of_div_inventory_item_name_2(self):
        self.log.info("[72/95] check text of #item_0_title_link > div.inventory_item_name")
        # Check that the element (div) found by CSS selector #item_0_title_link > div.inventory_item_name shows "Sauce Labs Bike Light"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='inventory_item_name '])[2]
        assert "Sauce Labs Bike Light" in find_healed(self.driver, [(By.CSS_SELECTOR, "#item_0_title_link > div.inventory_item_name"), (By.XPATH, "(//div[@class='inventory_item_name '])[2]")], 10, "text", "Sauce Labs Bike Light").text

    def check_text_of_div_inventory_item_name_3(self):
        self.log.info("[73/95] check text of #item_1_title_link > div.inventory_item_name")
        # Check that the element (div) found by CSS selector #item_1_title_link > div.inventory_item_name shows "Sauce Labs Bolt T-Shirt"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='inventory_item_name '])[3]
        assert "Sauce Labs Bolt T-Shirt" in find_healed(self.driver, [(By.CSS_SELECTOR, "#item_1_title_link > div.inventory_item_name"), (By.XPATH, "(//div[@class='inventory_item_name '])[3]")], 10, "text", "Sauce Labs Bolt T-Shirt").text

    def check_text_of_div_inventory_item_name_4(self):
        self.log.info("[74/95] check text of #item_5_title_link > div.inventory_item_name")
        # Check that the element (div) found by CSS selector #item_5_title_link > div.inventory_item_name shows "Sauce Labs Fleece Jacket"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='inventory_item_name '])[4]
        assert "Sauce Labs Fleece Jacket" in find_healed(self.driver, [(By.CSS_SELECTOR, "#item_5_title_link > div.inventory_item_name"), (By.XPATH, "(//div[@class='inventory_item_name '])[4]")], 10, "text", "Sauce Labs Fleece Jacket").text

    def check_text_of_div_inventory_item_name_5(self):
        self.log.info("[75/95] check text of #item_2_title_link > div.inventory_item_name")
        # Check that the element (div) found by CSS selector #item_2_title_link > div.inventory_item_name shows "Sauce Labs Onesie"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='inventory_item_name '])[5]
        assert "Sauce Labs Onesie" in find_healed(self.driver, [(By.CSS_SELECTOR, "#item_2_title_link > div.inventory_item_name"), (By.XPATH, "(//div[@class='inventory_item_name '])[5]")], 10, "text", "Sauce Labs Onesie").text

    def check_text_of_div_inventory_item_name_6(self):
        self.log.info("[76/95] check text of #item_3_title_link > div.inventory_item_name")
        # Check that the element (div) found by CSS selector #item_3_title_link > div.inventory_item_name shows "Test.allTheThings() T-Shirt (Red)"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='inventory_item_name '])[6]
        assert "Test.allTheThings() T-Shirt (Red)" in find_healed(self.driver, [(By.CSS_SELECTOR, "#item_3_title_link > div.inventory_item_name"), (By.XPATH, "(//div[@class='inventory_item_name '])[6]")], 10, "text", "Test.allTheThings() T-Shirt (Red)").text
