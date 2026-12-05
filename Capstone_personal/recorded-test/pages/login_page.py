# Page object for https://www.saucedemo.com, recorded with SpoorWright on 2026-12-02
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage, find_healed


class LoginPage(BasePage):
    # One class for one page of the site. Its locators are listed first, then one method for each thing the
    # recording did on this page. The test file calls these methods in the order they were recorded.
    URL = "https://www.saucedemo.com"

    # Locators: each one is a way to find an element, written once so a change is made in one place
    USER_NAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    REACT_BURGER_MENU_BTN = (By.ID, "react-burger-menu-btn")
    ADD_TO_CART_SAUCE_LABS_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")

    def open(self):
        self.log.info("Test started: 95 steps")
        self.log.info("[1/95] open https://www.saucedemo.com/")
        # Open https://www.saucedemo.com/
        self.driver.get("https://www.saucedemo.com/")

    def take_screenshot(self):
        self.screenshot("www_saucedemo")

    def click_user_name(self):
        self.log.info("Page now: %s | %s", self.driver.current_url, self.driver.title)
        self.log.info("[2/95] click user-name")
        # Click the user-name element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # A click can start a new page, so the next step may need to wait for it.
        # or Name: user-name
        # or CSS selector: #user-name
        # not self-healing: no other locator that reached it alone uses a different attribute
        self.driver.find_element(*self.USER_NAME).click()

    def enter_user_name(self, text):
        self.log.info("[3/95] type into user-name")
        # Type "standard_user" into the user-name element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The text is typed one key at a time, as a person would.
        # or Name: user-name
        # or CSS selector: #user-name
        # not self-healing: no other locator that reached it alone uses a different attribute
        self.driver.find_element(*self.USER_NAME).send_keys(text)

    def click_password(self):
        self.log.info("[4/95] click password")
        # Click the password element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # A click can start a new page, so the next step may need to wait for it.
        # or Name: password
        # or CSS selector: #password
        # not self-healing: no other locator that reached it alone uses a different attribute
        self.driver.find_element(*self.PASSWORD).click()

    def enter_password(self, text):
        self.log.info("[5/95] type into password")
        # Type the password into the password element (fill in your own)
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # or Name: password
        # or CSS selector: #password
        # not self-healing: no other locator that reached it alone uses a different attribute
        # Password blocked for security, please update manually or refer README.txt
        self.driver.find_element(*self.PASSWORD).send_keys(text)

    def click_login_button(self):
        self.log.info("[6/95] click login-button")
        # Click the login-button element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # A click can start a new page, so the next step may need to wait for it.
        # or Class name: submit-button
        # or Name: login-button
        find_healed(self.driver, [(By.ID, "login-button"), (By.CLASS_NAME, "submit-button")]).click()

    def check_text_of_react_burger_menu_btn(self):
        self.log.info("[7/95] check text of react-burger-menu-btn")
        # Check that the react-burger-menu-btn element shows "Open Menu"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or CSS selector: #react-burger-menu-btn
        # or XPath: //*[@id='react-burger-menu-btn']
        # not self-healing: no other locator that reached it alone uses a different attribute
        WebDriverWait(self.driver, 10, ignored_exceptions=(StaleElementReferenceException,)).until(
            lambda d: any("Open Menu" in " ".join(e.text.split()) for e in d.find_elements(*self.REACT_BURGER_MENU_BTN))
        )

    def check_text_of_span_title(self):
        self.log.info("[8/95] check text of span.title")
        # Check that the element (span) found by CSS selector span.title shows "Products"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//span)[2]
        # or Class name: title
        assert "Products" in find_healed(self.driver, [(By.CSS_SELECTOR, "span.title"), (By.XPATH, "(//span)[2]")], 10, "text", "Products").text

    def check_text_of_span_active_option(self):
        self.log.info("[9/95] check text of span.active_option")
        # Check that the element (span) found by CSS selector span.active_option shows "Name (A to Z)"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//span)[4]
        # or Class name: active_option
        assert "Name (A to Z)" in find_healed(self.driver, [(By.CSS_SELECTOR, "span.active_option"), (By.XPATH, "(//span)[4]")], 10, "text", "Name (A to Z)").text

    def check_text_of_div_inventory_item_name(self):
        self.log.info("[10/95] check text of #item_4_title_link > div.inventory_item_name")
        # Check that the element (div) found by CSS selector #item_4_title_link > div.inventory_item_name shows "Sauce Labs Backpack"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='inventory_item_name '])[1]
        assert "Sauce Labs Backpack" in find_healed(self.driver, [(By.CSS_SELECTOR, "#item_4_title_link > div.inventory_item_name"), (By.XPATH, "(//div[@class='inventory_item_name '])[1]")], 10, "text", "Sauce Labs Backpack").text

    def check_text_of_add_to_cart_sauce_labs_backpack(self):
        self.log.info("[11/95] check text of add-to-cart-sauce-labs-backpack")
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
        self.log.info("[12/95] check text of #item_0_title_link > div.inventory_item_name")
        # Check that the element (div) found by CSS selector #item_0_title_link > div.inventory_item_name shows "Sauce Labs Bike Light"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='inventory_item_name '])[2]
        assert "Sauce Labs Bike Light" in find_healed(self.driver, [(By.CSS_SELECTOR, "#item_0_title_link > div.inventory_item_name"), (By.XPATH, "(//div[@class='inventory_item_name '])[2]")], 10, "text", "Sauce Labs Bike Light").text

    def check_text_of_div_inventory_item_name_3(self):
        self.log.info("[13/95] check text of #item_1_title_link > div.inventory_item_name")
        # Check that the element (div) found by CSS selector #item_1_title_link > div.inventory_item_name shows "Sauce Labs Bolt T-Shirt"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='inventory_item_name '])[3]
        assert "Sauce Labs Bolt T-Shirt" in find_healed(self.driver, [(By.CSS_SELECTOR, "#item_1_title_link > div.inventory_item_name"), (By.XPATH, "(//div[@class='inventory_item_name '])[3]")], 10, "text", "Sauce Labs Bolt T-Shirt").text

    def check_text_of_div_inventory_item_name_4(self):
        self.log.info("[14/95] check text of #item_5_title_link > div.inventory_item_name")
        # Check that the element (div) found by CSS selector #item_5_title_link > div.inventory_item_name shows "Sauce Labs Fleece Jacket"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='inventory_item_name '])[4]
        assert "Sauce Labs Fleece Jacket" in find_healed(self.driver, [(By.CSS_SELECTOR, "#item_5_title_link > div.inventory_item_name"), (By.XPATH, "(//div[@class='inventory_item_name '])[4]")], 10, "text", "Sauce Labs Fleece Jacket").text

    def check_text_of_div_inventory_item_name_5(self):
        self.log.info("[15/95] check text of #item_2_title_link > div.inventory_item_name")
        # Check that the element (div) found by CSS selector #item_2_title_link > div.inventory_item_name shows "Sauce Labs Onesie"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='inventory_item_name '])[5]
        assert "Sauce Labs Onesie" in find_healed(self.driver, [(By.CSS_SELECTOR, "#item_2_title_link > div.inventory_item_name"), (By.XPATH, "(//div[@class='inventory_item_name '])[5]")], 10, "text", "Sauce Labs Onesie").text

    def check_text_of_div_inventory_item_name_6(self):
        self.log.info("[16/95] check text of #item_3_title_link > div.inventory_item_name")
        # Check that the element (div) found by CSS selector #item_3_title_link > div.inventory_item_name shows "Test.allTheThings() T-Shirt (Red)"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//div[@class='inventory_item_name '])[6]
        assert "Test.allTheThings() T-Shirt (Red)" in find_healed(self.driver, [(By.CSS_SELECTOR, "#item_3_title_link > div.inventory_item_name"), (By.XPATH, "(//div[@class='inventory_item_name '])[6]")], 10, "text", "Test.allTheThings() T-Shirt (Red)").text
