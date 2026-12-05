import csv
import logging
from presentation.pages.login_page import LoginPage
from presentation.pages.checkout_page import CartPage, CheckoutPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logger = logging.getLogger("uss_suite")

# writes name, description and price of each purchased item to a csv file
def save_purchases(items, browser):
    filename = "reports/purchases_" + browser + ".csv"
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["name", "description", "price"]
        )
        writer.writeheader()
        writer.writerows(items)
    return filename

def test_purchase_items(driver):

    browser = driver.capabilities["browserName"]
    logger.info(f"Starting purchase test on {browser}")

    try:
        LoginPage(driver).load().login("standard_user", "secret_sauce")

        # wait for the product list before clicking anything
        WebDriverWait(driver, 10).until(
            EC.url_contains("/inventory.html")
        )

        # add the items from the recording
        logger.info("Adding items to the cart")
        driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
        driver.find_element(By.ID, "add-to-cart-sauce-labs-bolt-t-shirt").click()
        driver.find_element(By.ID, "add-to-cart-sauce-labs-onesie").click()
        driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()
        driver.find_element(By.ID, "add-to-cart-test.allthethings()-t-shirt-(red)").click()

        # open the cart
        logger.info("Opening the cart")
        driver.find_element(By.CSS_SELECTOR, "a.shopping_cart_link").click()
        WebDriverWait(driver, 10).until(
            EC.url_contains("/cart.html")
        )

        cart = CartPage(driver)
        count = cart.item_count()
        assert count == 5
        cart.checkout()

        checkout = CheckoutPage(driver)
        checkout.enter_details("Joe", "Bagarella", "55121")

        # read the items before finishing, this is what gets purchased
        items = checkout.read_items()
        assert len(items) == count

        checkout.finish()
        message = checkout.confirmation_text()
        logger.info(f"Confirmation: {message}")
        assert "Thank you" in message

        filename = save_purchases(items, browser)
        logger.info(f"PASS: purchase saved to {filename}")

    except Exception:
        logger.exception("Purchase test encountered an error")
        raise
