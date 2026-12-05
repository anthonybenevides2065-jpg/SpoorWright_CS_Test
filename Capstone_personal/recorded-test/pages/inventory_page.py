# Page object for https://www.saucedemo.com/inventory.html, recorded with SpoorWright on 2026-12-02
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage, find_healed


class InventoryPage(BasePage):
    # One class for one page of the site. Its locators are listed first, then one method for each thing the
    # recording did on this page. The test file calls these methods in the order they were recorded.
    URL = "https://www.saucedemo.com/inventory.html"

    # Locators: each one is a way to find an element, written once so a change is made in one place
    ADD_TO_CART_SAUCE_LABS_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    ADD_TO_CART_SAUCE_LABS_BOLT_T_SHIRT = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
    ADD_TO_CART_SAUCE_LABS_ONESIE = (By.ID, "add-to-cart-sauce-labs-onesie")
    ADD_TO_CART_SAUCE_LABS_BIKE_LIGHT = (By.ID, "add-to-cart-sauce-labs-bike-light")
    ADD_TO_CART_SAUCE_LABS_FLEECE_JACKET = (By.ID, "add-to-cart-sauce-labs-fleece-jacket")
    REMOVE_SAUCE_LABS_ONESIE = (By.ID, "remove-sauce-labs-onesie")
    REACT_BURGER_MENU_BTN = (By.ID, "react-burger-menu-btn")
    REACT_BURGER_CROSS_BTN = (By.ID, "react-burger-cross-btn")
    LOGIN_CREDENTIALS = (By.ID, "login_credentials")

    def take_screenshot(self):
        self.screenshot("swag_labs")

    def check_url(self):
        self.log.info("Page now: %s | %s", self.driver.current_url, self.driver.title)
        self.log.info("[17/95] check address /inventory.html")
        # Check that the address contains "/inventory.html"
        # It waits up to 10 seconds, because the page may still be arriving.
        WebDriverWait(self.driver, 10).until(EC.url_contains("/inventory.html"))

    def log_message(self):
        self.log.info("Opened Swag Labs")

    def take_screenshot_2(self):
        self.screenshot("inventory_page")

    def click_add_to_cart_sauce_labs_backpack(self):
        self.log.info("[18/95] click add-to-cart-sauce-labs-backpack")
        # Click the add-to-cart-sauce-labs-backpack element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # A click can start a new page, so the next step may need to wait for it.
        # or Name: add-to-cart-sauce-labs-backpack
        # or CSS selector: #add-to-cart-sauce-labs-backpack
        # not self-healing: no other locator that reached it alone uses a different attribute
        self.driver.find_element(*self.ADD_TO_CART_SAUCE_LABS_BACKPACK).click()

    def check_text_of_remove_sauce_labs_backpack(self):
        self.log.info("[19/95] check text of remove-sauce-labs-backpack")
        # Check that the remove-sauce-labs-backpack element shows "Remove"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or Class name: btn_secondary
        # or Name: remove-sauce-labs-backpack
        assert "Remove" in find_healed(self.driver, [(By.ID, "remove-sauce-labs-backpack"), (By.CLASS_NAME, "btn_secondary")], 10, "text", "Remove").text

    def click_add_to_cart_sauce_labs_bolt_t_shirt(self):
        self.log.info("[20/95] click add-to-cart-sauce-labs-bolt-t-shirt")
        # Click the add-to-cart-sauce-labs-bolt-t-shirt element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # A click can start a new page, so the next step may need to wait for it.
        # or Name: add-to-cart-sauce-labs-bolt-t-shirt
        # or CSS selector: #add-to-cart-sauce-labs-bolt-t-shirt
        # not self-healing: no other locator that reached it alone uses a different attribute
        self.driver.find_element(*self.ADD_TO_CART_SAUCE_LABS_BOLT_T_SHIRT).click()

    def click_add_to_cart_sauce_labs_onesie(self):
        self.log.info("[21/95] click add-to-cart-sauce-labs-onesie")
        # Click the add-to-cart-sauce-labs-onesie element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # A click can start a new page, so the next step may need to wait for it.
        # or Name: add-to-cart-sauce-labs-onesie
        # or CSS selector: #add-to-cart-sauce-labs-onesie
        # not self-healing: no other locator that reached it alone uses a different attribute
        self.driver.find_element(*self.ADD_TO_CART_SAUCE_LABS_ONESIE).click()

    def click_add_to_cart_sauce_labs_bike_light(self):
        self.log.info("[22/95] click add-to-cart-sauce-labs-bike-light")
        # Click the add-to-cart-sauce-labs-bike-light element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # A click can start a new page, so the next step may need to wait for it.
        # or Name: add-to-cart-sauce-labs-bike-light
        # or CSS selector: #add-to-cart-sauce-labs-bike-light
        # not self-healing: no other locator that reached it alone uses a different attribute
        self.driver.find_element(*self.ADD_TO_CART_SAUCE_LABS_BIKE_LIGHT).click()

    def click_add_to_cart_sauce_labs_fleece_jacket(self):
        self.log.info("[23/95] click add-to-cart-sauce-labs-fleece-jacket")
        # Click the add-to-cart-sauce-labs-fleece-jacket element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # A click can start a new page, so the next step may need to wait for it.
        # or Name: add-to-cart-sauce-labs-fleece-jacket
        # or CSS selector: #add-to-cart-sauce-labs-fleece-jacket
        # not self-healing: no other locator that reached it alone uses a different attribute
        self.driver.find_element(*self.ADD_TO_CART_SAUCE_LABS_FLEECE_JACKET).click()

    def click_add_to_cart_test_allthethings_t_shirt_re(self):
        self.log.info("[24/95] click add-to-cart-test.allthethings()-t-shirt-(red)")
        # Click the add-to-cart-test.allthethings()-t-shirt-(red) element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # A click can start a new page, so the next step may need to wait for it.
        # or CSS selector: #add-to-cart-test\.allthethings\(\)-t-shirt-\(red\)
        # or Class name: btn_primary
        find_healed(self.driver, [(By.ID, "add-to-cart-test.allthethings()-t-shirt-(red)"), (By.CSS_SELECTOR, "#add-to-cart-test\\.allthethings\\(\\)-t-shirt-\\(red\\)"), (By.CLASS_NAME, "btn_primary")]).click()

    def click_remove_sauce_labs_onesie(self):
        self.log.info("[25/95] click remove-sauce-labs-onesie")
        # Click the remove-sauce-labs-onesie element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # A click can start a new page, so the next step may need to wait for it.
        # or Name: remove-sauce-labs-onesie
        # or CSS selector: #remove-sauce-labs-onesie
        # not self-healing: no other locator that reached it alone uses a different attribute
        self.driver.find_element(*self.REMOVE_SAUCE_LABS_ONESIE).click()

    def check_text_of_add_to_cart_sauce_labs_onesie(self):
        self.log.info("[26/95] check text of add-to-cart-sauce-labs-onesie")
        # Check that the add-to-cart-sauce-labs-onesie element shows "Add to cart"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or Class name: btn_primary
        # or Name: add-to-cart-sauce-labs-onesie
        assert "Add to cart" in find_healed(self.driver, [(By.ID, "add-to-cart-sauce-labs-onesie"), (By.CLASS_NAME, "btn_primary")], 10, "text", "Add to cart").text

    def click_a_shopping_cart_link(self):
        self.log.info("[27/95] click a.shopping_cart_link")
        # Click the element (a) found by CSS selector a.shopping_cart_link
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # A click can start a new page, so the next step may need to wait for it.
        # or XPath: //a[@class='shopping_cart_link']
        # or Link text: 5
        find_healed(self.driver, [(By.CSS_SELECTOR, "a.shopping_cart_link"), (By.XPATH, "//a[@class='shopping_cart_link']"), (By.LINK_TEXT, "5")]).click()

    def check_text_of_span_title(self):
        self.log.info("[28/95] check text of span.title")
        # Check that the element (span) found by CSS selector span.title shows "Your Cart"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//span)[3]
        # or Class name: title
        assert "Your Cart" in find_healed(self.driver, [(By.CSS_SELECTOR, "span.title"), (By.XPATH, "(//span)[3]")], 10, "text", "Your Cart").text

    def check_text_of_div_cart_quantity_label(self):
        self.log.info("[29/95] check text of div.cart_quantity_label")
        # Check that the element (div) found by CSS selector div.cart_quantity_label shows "QTY"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: //div[@class='cart_quantity_label']
        # or Class name: cart_quantity_label
        assert "QTY" in find_healed(self.driver, [(By.CSS_SELECTOR, "div.cart_quantity_label"), (By.XPATH, "//div[@class='cart_quantity_label']")], 10, "text", "QTY").text

    def check_text_of_div_cart_desc_label(self):
        self.log.info("[30/95] check text of div.cart_desc_label")
        # Check that the element (div) found by CSS selector div.cart_desc_label shows "Description"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: //div[@class='cart_desc_label']
        # or Class name: cart_desc_label
        assert "Description" in find_healed(self.driver, [(By.CSS_SELECTOR, "div.cart_desc_label"), (By.XPATH, "//div[@class='cart_desc_label']")], 10, "text", "Description").text

    def check_text_of_continue_shopping(self):
        self.log.info("[31/95] check text of continue-shopping")
        # Check that the continue-shopping element shows "Continue Shopping"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or Class name: back
        # or Name: continue-shopping
        assert "Continue Shopping" in find_healed(self.driver, [(By.ID, "continue-shopping"), (By.CLASS_NAME, "back")], 10, "text", "Continue Shopping").text

    def check_text_of_checkout(self):
        self.log.info("[32/95] check text of checkout")
        # Check that the checkout element shows "Checkout"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or Class name: btn_action
        # or Name: checkout
        assert "Checkout" in find_healed(self.driver, [(By.ID, "checkout"), (By.CLASS_NAME, "btn_action")], 10, "text", "Checkout").text

    def take_screenshot_3(self):
        self.screenshot("swag_labs")

    def check_url_2(self):
        self.log.info("Page now: %s | %s", self.driver.current_url, self.driver.title)
        self.log.info("[77/95] check address /inventory.html")
        # Check that the address contains "/inventory.html"
        # It waits up to 10 seconds, because the page may still be arriving.
        WebDriverWait(self.driver, 10).until(EC.url_contains("/inventory.html"))

    def log_message_2(self):
        self.log.info("Opened Swag Labs")

    def take_screenshot_4(self):
        self.screenshot("inventory_page")

    def click_react_burger_menu_btn(self):
        self.log.info("[78/95] click react-burger-menu-btn")
        # Click the react-burger-menu-btn element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # A click can start a new page, so the next step may need to wait for it.
        # or CSS selector: #react-burger-menu-btn
        # or XPath: //*[@id='react-burger-menu-btn']
        # not self-healing: no other locator that reached it alone uses a different attribute
        self.driver.find_element(*self.REACT_BURGER_MENU_BTN).click()

    def check_text_of_inventory_sidebar_link(self):
        self.log.info("[79/95] check text of inventory_sidebar_link")
        # Check that the inventory_sidebar_link element shows "All Items"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or Link text: All Items
        # or Partial link text: All Items
        assert "All Items" in find_healed(self.driver, [(By.ID, "inventory_sidebar_link"), (By.LINK_TEXT, "All Items"), (By.PARTIAL_LINK_TEXT, "All Items")], 10, "text", "All Items").text

    def check_text_of_dynamic_catalog_sidebar_link(self):
        self.log.info("[80/95] check text of dynamic_catalog_sidebar_link")
        # Check that the dynamic_catalog_sidebar_link element shows "Dynamic Catalog"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or Link text: Dynamic Catalog
        # or Partial link text: Dynamic Catalog
        assert "Dynamic Catalog" in find_healed(self.driver, [(By.ID, "dynamic_catalog_sidebar_link"), (By.LINK_TEXT, "Dynamic Catalog"), (By.PARTIAL_LINK_TEXT, "Dynamic Catalog")], 10, "text", "Dynamic Catalog").text

    def check_text_of_about_sidebar_link(self):
        self.log.info("[81/95] check text of about_sidebar_link")
        # Check that the about_sidebar_link element shows "About"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or Link text: About
        # or Partial link text: About
        assert "About" in find_healed(self.driver, [(By.ID, "about_sidebar_link"), (By.LINK_TEXT, "About"), (By.PARTIAL_LINK_TEXT, "About")], 10, "text", "About").text

    def check_text_of_logout_sidebar_link(self):
        self.log.info("[82/95] check text of logout_sidebar_link")
        # Check that the logout_sidebar_link element shows "Logout"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or Link text: Logout
        # or Partial link text: Logout
        assert "Logout" in find_healed(self.driver, [(By.ID, "logout_sidebar_link"), (By.LINK_TEXT, "Logout"), (By.PARTIAL_LINK_TEXT, "Logout")], 10, "text", "Logout").text

    def check_text_of_reset_sidebar_link(self):
        self.log.info("[83/95] check text of reset_sidebar_link")
        # Check that the reset_sidebar_link element shows "Reset App State"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or Link text: Reset App State
        # or Partial link text: Reset App State
        assert "Reset App State" in find_healed(self.driver, [(By.ID, "reset_sidebar_link"), (By.LINK_TEXT, "Reset App State"), (By.PARTIAL_LINK_TEXT, "Reset App State")], 10, "text", "Reset App State").text

    def check_text_of_react_burger_cross_btn(self):
        self.log.info("[84/95] check text of react-burger-cross-btn")
        # Check that the react-burger-cross-btn element shows "Close Menu"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or CSS selector: #react-burger-cross-btn
        # or XPath: //*[@id='react-burger-cross-btn']
        # not self-healing: no other locator that reached it alone uses a different attribute
        WebDriverWait(self.driver, 10, ignored_exceptions=(StaleElementReferenceException,)).until(
            lambda d: any("Close Menu" in " ".join(e.text.split()) for e in d.find_elements(*self.REACT_BURGER_CROSS_BTN))
        )

    def click_logout_sidebar_link(self):
        self.log.info("[85/95] click logout_sidebar_link")
        # Click the logout_sidebar_link element
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # A click can start a new page, so the next step may need to wait for it.
        # or Link text: Logout
        # or Partial link text: Logout
        find_healed(self.driver, [(By.ID, "logout_sidebar_link"), (By.LINK_TEXT, "Logout"), (By.PARTIAL_LINK_TEXT, "Logout")]).click()

    def check_text_of_login_credentials(self):
        self.log.info("[86/95] check text of login_credentials")
        # Check that the login_credentials element shows "Accepted usernames are:"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or CSS selector: #login_credentials
        # or XPath: //*[@id='login_credentials']
        # not self-healing: no other locator that reached it alone uses a different attribute
        WebDriverWait(self.driver, 10, ignored_exceptions=(StaleElementReferenceException,)).until(
            lambda d: any("Accepted usernames are:" in " ".join(e.text.split()) for e in d.find_elements(*self.LOGIN_CREDENTIALS))
        )

    def check_text_of_login_credentials_2(self):
        self.log.info("[87/95] check text of login_credentials")
        # Check that the login_credentials element shows "standard_user"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or CSS selector: #login_credentials
        # or XPath: //*[@id='login_credentials']
        # not self-healing: no other locator that reached it alone uses a different attribute
        WebDriverWait(self.driver, 10, ignored_exceptions=(StaleElementReferenceException,)).until(
            lambda d: any("standard_user" in " ".join(e.text.split()) for e in d.find_elements(*self.LOGIN_CREDENTIALS))
        )

    def check_text_of_login_credentials_3(self):
        self.log.info("[88/95] check text of login_credentials")
        # Check that the login_credentials element shows "locked_out_user"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or CSS selector: #login_credentials
        # or XPath: //*[@id='login_credentials']
        # not self-healing: no other locator that reached it alone uses a different attribute
        WebDriverWait(self.driver, 10, ignored_exceptions=(StaleElementReferenceException,)).until(
            lambda d: any("locked_out_user" in " ".join(e.text.split()) for e in d.find_elements(*self.LOGIN_CREDENTIALS))
        )

    def check_text_of_login_credentials_4(self):
        self.log.info("[89/95] check text of login_credentials")
        # Check that the login_credentials element shows "problem_user"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or CSS selector: #login_credentials
        # or XPath: //*[@id='login_credentials']
        # not self-healing: no other locator that reached it alone uses a different attribute
        WebDriverWait(self.driver, 10, ignored_exceptions=(StaleElementReferenceException,)).until(
            lambda d: any("problem_user" in " ".join(e.text.split()) for e in d.find_elements(*self.LOGIN_CREDENTIALS))
        )

    def check_text_of_login_credentials_5(self):
        self.log.info("[90/95] check text of login_credentials")
        # Check that the login_credentials element shows "performance_glitch_user"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or CSS selector: #login_credentials
        # or XPath: //*[@id='login_credentials']
        # not self-healing: no other locator that reached it alone uses a different attribute
        WebDriverWait(self.driver, 10, ignored_exceptions=(StaleElementReferenceException,)).until(
            lambda d: any("performance_glitch_user" in " ".join(e.text.split()) for e in d.find_elements(*self.LOGIN_CREDENTIALS))
        )

    def check_text_of_login_credentials_6(self):
        self.log.info("[91/95] check text of login_credentials")
        # Check that the login_credentials element shows "error_user"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or CSS selector: #login_credentials
        # or XPath: //*[@id='login_credentials']
        # not self-healing: no other locator that reached it alone uses a different attribute
        WebDriverWait(self.driver, 10, ignored_exceptions=(StaleElementReferenceException,)).until(
            lambda d: any("error_user" in " ".join(e.text.split()) for e in d.find_elements(*self.LOGIN_CREDENTIALS))
        )

    def check_text_of_login_credentials_7(self):
        self.log.info("[92/95] check text of login_credentials")
        # Check that the login_credentials element shows "visual_user"
        # It is found by ID: an ID is meant to be unique on the page, so it is the steadiest way to find an element.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or CSS selector: #login_credentials
        # or XPath: //*[@id='login_credentials']
        # not self-healing: no other locator that reached it alone uses a different attribute
        WebDriverWait(self.driver, 10, ignored_exceptions=(StaleElementReferenceException,)).until(
            lambda d: any("visual_user" in " ".join(e.text.split()) for e in d.find_elements(*self.LOGIN_CREDENTIALS))
        )

    def check_text_of_h4(self):
        self.log.info("[93/95] check text of #login_credentials > h4")
        # Check that the element (h4) found by CSS selector #login_credentials > h4 shows "Accepted usernames are:"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: (//h4)[1]
        assert "Accepted usernames are:" in find_healed(self.driver, [(By.CSS_SELECTOR, "#login_credentials > h4"), (By.XPATH, "(//h4)[1]")], 10, "text", "Accepted usernames are:").text

    def check_text_of_div_login_password(self):
        self.log.info("[94/95] check text of div.login_password")
        # Check that the element (div) found by CSS selector div.login_password shows "Password for all users:"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: //div[@class='login_password']
        # or Class name: login_password
        assert "Password for all users:" in find_healed(self.driver, [(By.CSS_SELECTOR, "div.login_password"), (By.XPATH, "//div[@class='login_password']")], 10, "text", "Password for all users:").text

    def check_text_of_div_login_password_2(self):
        self.log.info("[95/95] check text of div.login_password")
        # Check that the element (div) found by CSS selector div.login_password shows "secret_sauce"
        # It is found by CSS selector: a CSS selector describes the element by its tag, classes and attributes.
        # The check keeps looking the element up until the text appears, so a page that redraws does not cause a stale element error.
        # or XPath: //div[@class='login_password']
        # or Class name: login_password
        assert "secret_sauce" in find_healed(self.driver, [(By.CSS_SELECTOR, "div.login_password"), (By.XPATH, "//div[@class='login_password']")], 10, "text", "secret_sauce").text
