# Recorded with SpoorWright on 2026-12-02
# This test only says what happens and in what order. How each thing is done lives in the page files under pages/,
# and the browser itself comes from the driver fixture in conftest.py. Run it with: pytest
from selenium.common.exceptions import ElementClickInterceptedException, ElementNotInteractableException, NoSuchElementException, StaleElementReferenceException, TimeoutException, WebDriverException
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.saucedemo_checkout_page import SaucedemoCheckoutPage
from pages.checkout_page2 import CheckoutPage2
from pages.base_page import log_failure


def test_recorded_test(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)
    saucedemo_checkout_page = SaucedemoCheckoutPage(driver)
    checkout_page2 = CheckoutPage2(driver)

    # Password blocked for security, please update manually
    try:
        # Open https://www.saucedemo.com/
        login_page.open()
        login_page.take_screenshot()
        # Click the user-name element
        login_page.click_user_name()
        # Type "standard_user" into the user-name element
        login_page.enter_user_name("standard_user")
        # Click the password element
        login_page.click_password()
        # Type the password into the password element (fill in your own)
        login_page.enter_password("secret_sauce")
        # Click the login-button element
        login_page.click_login_button()
        # Check that the react-burger-menu-btn element shows "Open Menu"
        login_page.check_text_of_react_burger_menu_btn()
        # Check that the element (span) found by CSS selector span.title shows "Products"
        login_page.check_text_of_span_title()
        # Check that the element (span) found by CSS selector span.active_option shows "Name (A to Z)"
        login_page.check_text_of_span_active_option()
        # Check that the element (div) found by CSS selector #item_4_title_link > div.inventory_item_name shows "Sauce Labs Backpack"
        login_page.check_text_of_div_inventory_item_name()
        # Check that the add-to-cart-sauce-labs-backpack element shows "Add to cart"
        login_page.check_text_of_add_to_cart_sauce_labs_backpack()
        # Check that the element (div) found by CSS selector #item_0_title_link > div.inventory_item_name shows "Sauce Labs Bike Light"
        login_page.check_text_of_div_inventory_item_name_2()
        # Check that the element (div) found by CSS selector #item_1_title_link > div.inventory_item_name shows "Sauce Labs Bolt T-Shirt"
        login_page.check_text_of_div_inventory_item_name_3()
        # Check that the element (div) found by CSS selector #item_5_title_link > div.inventory_item_name shows "Sauce Labs Fleece Jacket"
        login_page.check_text_of_div_inventory_item_name_4()
        # Check that the element (div) found by CSS selector #item_2_title_link > div.inventory_item_name shows "Sauce Labs Onesie"
        login_page.check_text_of_div_inventory_item_name_5()
        # Check that the element (div) found by CSS selector #item_3_title_link > div.inventory_item_name shows "Test.allTheThings() T-Shirt (Red)"
        login_page.check_text_of_div_inventory_item_name_6()
        inventory_page.take_screenshot()
        # Check that the address contains "/inventory.html"
        inventory_page.check_url()
        inventory_page.log_message()
        inventory_page.take_screenshot_2()
        # Click the add-to-cart-sauce-labs-backpack element
        inventory_page.click_add_to_cart_sauce_labs_backpack()
        # Check that the remove-sauce-labs-backpack element shows "Remove"
        inventory_page.check_text_of_remove_sauce_labs_backpack()
        # Click the add-to-cart-sauce-labs-bolt-t-shirt element
        inventory_page.click_add_to_cart_sauce_labs_bolt_t_shirt()
        # Click the add-to-cart-sauce-labs-onesie element
        inventory_page.click_add_to_cart_sauce_labs_onesie()
        # Click the add-to-cart-sauce-labs-bike-light element
        inventory_page.click_add_to_cart_sauce_labs_bike_light()
        # Click the add-to-cart-sauce-labs-fleece-jacket element
        inventory_page.click_add_to_cart_sauce_labs_fleece_jacket()
        # Click the add-to-cart-test.allthethings()-t-shirt-(red) element
        inventory_page.click_add_to_cart_test_allthethings_t_shirt_re()
        # Click the remove-sauce-labs-onesie element
        inventory_page.click_remove_sauce_labs_onesie()
        # Check that the add-to-cart-sauce-labs-onesie element shows "Add to cart"
        inventory_page.check_text_of_add_to_cart_sauce_labs_onesie()
        # Click the element (a) found by CSS selector a.shopping_cart_link
        inventory_page.click_a_shopping_cart_link()
        # Check that the element (span) found by CSS selector span.title shows "Your Cart"
        inventory_page.check_text_of_span_title()
        # Check that the element (div) found by CSS selector div.cart_quantity_label shows "QTY"
        inventory_page.check_text_of_div_cart_quantity_label()
        # Check that the element (div) found by CSS selector div.cart_desc_label shows "Description"
        inventory_page.check_text_of_div_cart_desc_label()
        # Check that the continue-shopping element shows "Continue Shopping"
        inventory_page.check_text_of_continue_shopping()
        # Check that the checkout element shows "Checkout"
        inventory_page.check_text_of_checkout()
        cart_page.take_screenshot()
        # Check that the address contains "/cart.html"
        cart_page.check_url()
        cart_page.log_message()
        cart_page.take_screenshot_2()
        # Click the remove-sauce-labs-bike-light element
        cart_page.click_remove_sauce_labs_bike_light()
        # Click the checkout element
        cart_page.click_checkout()
        # Check that the element (span) found by CSS selector span.title shows "Checkout: Your Information"
        cart_page.check_text_of_span_title()
        # Check that the cancel element shows "Cancel"
        cart_page.check_text_of_cancel()
        checkout_page.take_screenshot()
        # Check that the address contains "/checkout-step-one.html"
        checkout_page.check_url()
        checkout_page.log_message()
        checkout_page.take_screenshot_2()
        # Mouse over the root element
        checkout_page.mouse_over_root()
        # Click the first-name element
        checkout_page.click_first_name()
        # Type "Jack" into the first-name element
        checkout_page.enter_first_name("Jack")
        # Type "Black" into the last-name element
        checkout_page.enter_last_name("Black")
        # Context click the postal-code element
        checkout_page.context_click_postal_code()
        # Click the postal-code element
        checkout_page.click_postal_code()
        # Type "55121" into the postal-code element
        checkout_page.enter_postal_code("55121")
        # Click the continue element
        checkout_page.click_continue()
        # Check that the element (span) found by CSS selector span.title shows "Checkout: Overview"
        checkout_page.check_text_of_span_title()
        # Check that the element (div) found by CSS selector div.cart_quantity_label shows "QTY"
        checkout_page.check_text_of_div_cart_quantity_label()
        # Check that the element (div) found by CSS selector div.cart_desc_label shows "Description"
        checkout_page.check_text_of_div_cart_desc_label()
        # Check that the element (div) found by CSS selector #item_4_title_link > div.inventory_item_name shows "Sauce Labs Backpack"
        checkout_page.check_text_of_div_inventory_item_name()
        # Check that the element (div) found by CSS selector #item_1_title_link > div.inventory_item_name shows "Sauce Labs Bolt T-Shirt"
        checkout_page.check_text_of_div_inventory_item_name_2()
        # Check that the element (div) found by CSS selector #item_5_title_link > div.inventory_item_name shows "Sauce Labs Fleece Jacket"
        checkout_page.check_text_of_div_inventory_item_name_3()
        # Check that the element (div) found by CSS selector #item_3_title_link > div.inventory_item_name shows "Test.allTheThings() T-Shirt (Red)"
        checkout_page.check_text_of_div_inventory_item_name_4()
        # Check that the element (div) found by CSS selector div[data-test='payment-info-label'] shows "Payment Information:"
        checkout_page.check_text_of_div_summary_info_label()
        # Check that the element (div) found by CSS selector div[data-test='payment-info-value'] shows "SauceCard #31337"
        checkout_page.check_text_of_div_summary_value_label()
        # Check that the element (div) found by CSS selector div[data-test='shipping-info-label'] shows "Shipping Information:"
        checkout_page.check_text_of_div_summary_info_label_2()
        saucedemo_checkout_page.take_screenshot()
        # Check that the address contains "/checkout-step-two.html"
        saucedemo_checkout_page.check_url()
        saucedemo_checkout_page.log_message()
        saucedemo_checkout_page.take_screenshot_2()
        # Click the finish element
        saucedemo_checkout_page.click_finish()
        # Check that the element (h2) found by CSS selector h2.complete-header shows "Thank you for your order!"
        saucedemo_checkout_page.check_text_of_h2_complete_header()
        # Check that the element (span) found by CSS selector span.title shows "Checkout: Complete!"
        saucedemo_checkout_page.check_text_of_span_title()
        # Check that the element (div) found by CSS selector div.complete-text shows "Your order has been dispatched, and will arrive just as fast as the pony can get"
        saucedemo_checkout_page.check_text_of_div_complete_text()
        # Check that the back-to-products element shows "Back Home"
        saucedemo_checkout_page.check_text_of_back_to_products()
        # Check that the generate-pdf-order element shows "Generate PDF order"
        saucedemo_checkout_page.check_text_of_generate_pdf_order()
        checkout_page2.take_screenshot()
        # Check that the address contains "/checkout-complete.html"
        checkout_page2.check_url()
        checkout_page2.log_message()
        checkout_page2.take_screenshot_2()
        # Mouse over the root element
        checkout_page2.mouse_over_root()
        # Click the generate-pdf-order element
        checkout_page2.click_generate_pdf_order()
        # Click the back-to-products element
        checkout_page2.click_back_to_products()
        # Check that the element (span) found by CSS selector span.title shows "Products"
        checkout_page2.check_text_of_span_title()
        # Check that the element (span) found by CSS selector span.active_option shows "Name (A to Z)"
        checkout_page2.check_text_of_span_active_option()
        # Check that the element (div) found by CSS selector #item_4_title_link > div.inventory_item_name shows "Sauce Labs Backpack"
        checkout_page2.check_text_of_div_inventory_item_name()
        # Check that the add-to-cart-sauce-labs-backpack element shows "Add to cart"
        checkout_page2.check_text_of_add_to_cart_sauce_labs_backpack()
        # Check that the element (div) found by CSS selector #item_0_title_link > div.inventory_item_name shows "Sauce Labs Bike Light"
        checkout_page2.check_text_of_div_inventory_item_name_2()
        # Check that the element (div) found by CSS selector #item_1_title_link > div.inventory_item_name shows "Sauce Labs Bolt T-Shirt"
        checkout_page2.check_text_of_div_inventory_item_name_3()
        # Check that the element (div) found by CSS selector #item_5_title_link > div.inventory_item_name shows "Sauce Labs Fleece Jacket"
        checkout_page2.check_text_of_div_inventory_item_name_4()
        # Check that the element (div) found by CSS selector #item_2_title_link > div.inventory_item_name shows "Sauce Labs Onesie"
        checkout_page2.check_text_of_div_inventory_item_name_5()
        # Check that the element (div) found by CSS selector #item_3_title_link > div.inventory_item_name shows "Test.allTheThings() T-Shirt (Red)"
        checkout_page2.check_text_of_div_inventory_item_name_6()
        inventory_page.take_screenshot_3()
        # Check that the address contains "/inventory.html"
        inventory_page.check_url_2()
        inventory_page.log_message_2()
        inventory_page.take_screenshot_4()
        # Click the react-burger-menu-btn element
        inventory_page.click_react_burger_menu_btn()
        # Check that the inventory_sidebar_link element shows "All Items"
        inventory_page.check_text_of_inventory_sidebar_link()
        # Check that the dynamic_catalog_sidebar_link element shows "Dynamic Catalog"
        inventory_page.check_text_of_dynamic_catalog_sidebar_link()
        # Check that the about_sidebar_link element shows "About"
        inventory_page.check_text_of_about_sidebar_link()
        # Check that the logout_sidebar_link element shows "Logout"
        inventory_page.check_text_of_logout_sidebar_link()
        # Check that the reset_sidebar_link element shows "Reset App State"
        inventory_page.check_text_of_reset_sidebar_link()
        # Check that the react-burger-cross-btn element shows "Close Menu"
        inventory_page.check_text_of_react_burger_cross_btn()
        # Click the logout_sidebar_link element
        inventory_page.click_logout_sidebar_link()
        # Check that the login_credentials element shows "Accepted usernames are:"
        inventory_page.check_text_of_login_credentials()
        # Check that the login_credentials element shows "standard_user"
        inventory_page.check_text_of_login_credentials_2()
        # Check that the login_credentials element shows "locked_out_user"
        inventory_page.check_text_of_login_credentials_3()
        # Check that the login_credentials element shows "problem_user"
        inventory_page.check_text_of_login_credentials_4()
        # Check that the login_credentials element shows "performance_glitch_user"
        inventory_page.check_text_of_login_credentials_5()
        # Check that the login_credentials element shows "error_user"
        inventory_page.check_text_of_login_credentials_6()
        # Check that the login_credentials element shows "visual_user"
        inventory_page.check_text_of_login_credentials_7()
        # Check that the element (h4) found by CSS selector #login_credentials > h4 shows "Accepted usernames are:"
        inventory_page.check_text_of_h4()
        # Check that the element (div) found by CSS selector div.login_password shows "Password for all users:"
        inventory_page.check_text_of_div_login_password()
        # Check that the element (div) found by CSS selector div.login_password shows "secret_sauce"
        inventory_page.check_text_of_div_login_password_2()
    except AssertionError as e:
        log_failure(driver, e)
        raise
    except ElementClickInterceptedException as e:
        log_failure(driver, e)
        raise
    except ElementNotInteractableException as e:
        log_failure(driver, e)
        raise
    except NoSuchElementException as e:
        log_failure(driver, e)
        raise
    except StaleElementReferenceException as e:
        log_failure(driver, e)
        raise
    except TimeoutException as e:
        log_failure(driver, e)
        raise
    except WebDriverException as e:
        log_failure(driver, e)
        raise
    except Exception as e:
        log_failure(driver, e)
        raise
