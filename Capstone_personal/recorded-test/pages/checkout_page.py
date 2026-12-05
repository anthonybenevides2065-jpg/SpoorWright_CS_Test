# Page object for https://www.saucedemo.com/checkout-step-one.html, recorded with SpoorWright on 2026-12-02
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage, find_healed


class CheckoutPage(BasePage):
    # One class for one page of the site. Its locators are listed first, then one method for each thing the
    # recording did on this page. The test file calls these methods in the order they were recorded.
    URL = "https://www.saucedemo.com/checkout-step-one.html"

    # Locators: each one is a way to find an element, written once so a change is made in one place
    ROOT = (By.ID, "root")
    POSTAL_CODE = (By.ID, "postal-code")

    def take_screenshot(self):
        self.screenshot("swag_labs")

    def check_url(self):
        self.log.info("Page now: %s | %s", self.driver.current_url, self.driver.title)
        self.log.info("[38/95] check address /checkout-step-one.html")
        # Check that the address contains "/checkout-step-one.html"
        # It waits up to 10 seconds, because the page may still be arriving.
        WebDriverWait(self.driver, 10).until(EC.url_contains("/checkout-step-one.html"))

    def log_message(self):
        self.log.info("Opened Swag Labs")

    def take_screenshot_2(self):
        self.screenshot("checkout_page")

    def mouse_over_root(self):
        self.log.info("[39/95] mouse over root")
        ActionChains(self.driver).move_to_element(self.driver.find_element(*self.ROOT)).perform()

    def click_first_name(self):
        self.log.info("[40/95] click first-name")
        # Click the first-name element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # It waits for the element, because it took 0.2 seconds to show up while recording.
        # A click can start a new page, so the next step may need to wait for it.
        # or Name: firstName
        # or CSS selector: #first-name
        find_healed(self.driver, [(By.ID, "first-name"), (By.NAME, "firstName")], 10, "clickable").click()

    def enter_first_name(self, text):
        self.log.info("[41/95] type into first-name")
        # Type "Jack" into the first-name element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The text is typed one key at a time, as a person would.
        # or Name: firstName
        # or CSS selector: #first-name
        find_healed(self.driver, [(By.ID, "first-name"), (By.NAME, "firstName")]).send_keys(text)

    def enter_last_name(self, text):
        self.log.info("[42/95] type into last-name")
        # Type "Black" into the last-name element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The text is typed one key at a time, as a person would.
        # or Name: lastName
        # or CSS selector: #last-name
        find_healed(self.driver, [(By.ID, "last-name"), (By.NAME, "lastName")]).send_keys(text)

    def context_click_postal_code(self):
        self.log.info("[43/95] context click postal-code")
        ActionChains(self.driver).context_click(self.driver.find_element(*self.POSTAL_CODE)).perform()

    def click_postal_code(self):
        self.log.info("[44/95] click postal-code")
        # Click the postal-code element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # A click can start a new page, so the next step may need to wait for it.
        # or Name: postalCode
        # or CSS selector: #postal-code
        find_healed(self.driver, [(By.ID, "postal-code"), (By.NAME, "postalCode")]).click()

    def enter_postal_code(self, text):
        self.log.info("[45/95] type into postal-code")
        # Type "55121" into the postal-code element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The text is typed one key at a time, as a person would.
        # or Name: postalCode
        # or CSS selector: #postal-code
        find_healed(self.driver, [(By.ID, "postal-code"), (By.NAME, "postalCode")]).send_keys(text)

    def click_continue(self):
        self.log.info("[46/95] click continue")
        # Click the continue element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # A click can start a new page, so the next step may need to wait for it.
        # or Class name: submit-button
        # or Name: continue
        find_healed(self.driver, [(By.ID, "continue"), (By.CLASS_NAME, "submit-button")]).click()

    def check_text_of_span_title(self):
        self.log.info("[47/95] check text of span.title")
        # Check that the element (span) found by CSS selector span.title shows "Checkout: Overview"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//span)[3]
        # or Class name: title
        assert "Checkout: Overview" in find_healed(self.driver, [(By.CSS_SELECTOR, "span.title"), (By.XPATH, "(//span)[3]")], 10, "text", "Checkout: Overview").text

    def check_text_of_div_cart_quantity_label(self):
        self.log.info("[48/95] check text of div.cart_quantity_label")
        # Check that the element (div) found by CSS selector div.cart_quantity_label shows "QTY"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: //div[@class='cart_quantity_label']
        # or Class name: cart_quantity_label
        assert "QTY" in find_healed(self.driver, [(By.CSS_SELECTOR, "div.cart_quantity_label"), (By.XPATH, "//div[@class='cart_quantity_label']")], 10, "text", "QTY").text

    def check_text_of_div_cart_desc_label(self):
        self.log.info("[49/95] check text of div.cart_desc_label")
        # Check that the element (div) found by CSS selector div.cart_desc_label shows "Description"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: //div[@class='cart_desc_label']
        # or Class name: cart_desc_label
        assert "Description" in find_healed(self.driver, [(By.CSS_SELECTOR, "div.cart_desc_label"), (By.XPATH, "//div[@class='cart_desc_label']")], 10, "text", "Description").text

    def check_text_of_div_inventory_item_name(self):
        self.log.info("[50/95] check text of #item_4_title_link > div.inventory_item_name")
        # Check that the element (div) found by CSS selector #item_4_title_link > div.inventory_item_name shows "Sauce Labs Backpack"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='inventory_item_name'])[1]
        assert "Sauce Labs Backpack" in find_healed(self.driver, [(By.CSS_SELECTOR, "#item_4_title_link > div.inventory_item_name"), (By.XPATH, "(//div[@class='inventory_item_name'])[1]")], 10, "text", "Sauce Labs Backpack").text

    def check_text_of_div_inventory_item_name_2(self):
        self.log.info("[51/95] check text of #item_1_title_link > div.inventory_item_name")
        # Check that the element (div) found by CSS selector #item_1_title_link > div.inventory_item_name shows "Sauce Labs Bolt T-Shirt"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='inventory_item_name'])[2]
        assert "Sauce Labs Bolt T-Shirt" in find_healed(self.driver, [(By.CSS_SELECTOR, "#item_1_title_link > div.inventory_item_name"), (By.XPATH, "(//div[@class='inventory_item_name'])[2]")], 10, "text", "Sauce Labs Bolt T-Shirt").text

    def check_text_of_div_inventory_item_name_3(self):
        self.log.info("[52/95] check text of #item_5_title_link > div.inventory_item_name")
        # Check that the element (div) found by CSS selector #item_5_title_link > div.inventory_item_name shows "Sauce Labs Fleece Jacket"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='inventory_item_name'])[3]
        assert "Sauce Labs Fleece Jacket" in find_healed(self.driver, [(By.CSS_SELECTOR, "#item_5_title_link > div.inventory_item_name"), (By.XPATH, "(//div[@class='inventory_item_name'])[3]")], 10, "text", "Sauce Labs Fleece Jacket").text

    def check_text_of_div_inventory_item_name_4(self):
        self.log.info("[53/95] check text of #item_3_title_link > div.inventory_item_name")
        # Check that the element (div) found by CSS selector #item_3_title_link > div.inventory_item_name shows "Test.allTheThings() T-Shirt (Red)"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='inventory_item_name'])[4]
        assert "Test.allTheThings() T-Shirt (Red)" in find_healed(self.driver, [(By.CSS_SELECTOR, "#item_3_title_link > div.inventory_item_name"), (By.XPATH, "(//div[@class='inventory_item_name'])[4]")], 10, "text", "Test.allTheThings() T-Shirt (Red)").text

    def check_text_of_div_summary_info_label(self):
        self.log.info("[54/95] check text of div[data-test='payment-info-label']")
        # Check that the element (div) found by CSS selector div[data-test='payment-info-label'] shows "Payment Information:"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='summary_info_label'])[1]
        assert "Payment Information:" in find_healed(self.driver, [(By.CSS_SELECTOR, "div[data-test='payment-info-label']"), (By.XPATH, "(//div[@class='summary_info_label'])[1]")], 10, "text", "Payment Information:").text

    def check_text_of_div_summary_value_label(self):
        self.log.info("[55/95] check text of div[data-test='payment-info-value']")
        # Check that the element (div) found by CSS selector div[data-test='payment-info-value'] shows "SauceCard #31337"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='summary_value_label'])[1]
        assert "SauceCard #31337" in find_healed(self.driver, [(By.CSS_SELECTOR, "div[data-test='payment-info-value']"), (By.XPATH, "(//div[@class='summary_value_label'])[1]")], 10, "text", "SauceCard #31337").text

    def check_text_of_div_summary_info_label_2(self):
        self.log.info("[56/95] check text of div[data-test='shipping-info-label']")
        # Check that the element (div) found by CSS selector div[data-test='shipping-info-label'] shows "Shipping Information:"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='summary_info_label'])[2]
        assert "Shipping Information:" in find_healed(self.driver, [(By.CSS_SELECTOR, "div[data-test='shipping-info-label']"), (By.XPATH, "(//div[@class='summary_info_label'])[2]")], 10, "text", "Shipping Information:").text
