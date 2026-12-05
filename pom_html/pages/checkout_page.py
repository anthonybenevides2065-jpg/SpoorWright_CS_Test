import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from presentation.pages.base_page import BasePage

logger = logging.getLogger("uss_suite")

class CartPage(BasePage):

    ITEMS = (By.CLASS_NAME, 'cart_item')
    CHECKOUT_BUTTON = (By.ID, 'checkout')

    # waits for the cart rows and returns how many there are
    def item_count(self):
        self.wait.until(EC.presence_of_element_located(self.ITEMS))
        count = len(self.driver.find_elements(By.CLASS_NAME, "cart_item"))
        logger.info(f"Cart has {count} items")
        return count

    # clicks checkout
    def checkout(self):
        logger.info("Starting checkout")
        self.click(self.CHECKOUT_BUTTON)


class CheckoutPage(BasePage):

    FIRST_NAME = (By.ID, 'first-name')
    LAST_NAME = (By.ID, 'last-name')
    POSTAL_CODE = (By.ID, 'postal-code')
    CONTINUE_BUTTON = (By.ID, 'continue')
    ROWS = (By.CLASS_NAME, 'cart_item')
    FINISH_BUTTON = (By.ID, 'finish')
    CONFIRMATION = (By.CLASS_NAME, 'complete-header')

    # fills in the buyer details and moves to the order overview
    def enter_details(self, first_name, last_name, postal_code):
        logger.info("Entering the buyer details")
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.POSTAL_CODE, postal_code)
        self.click(self.CONTINUE_BUTTON)
        self.wait.until(EC.url_contains("checkout-step-two"))

    # reads name, description and price of every item on the overview
    def read_items(self):
        self.wait.until(EC.presence_of_element_located(self.ROWS))
        items = []
        for row in self.driver.find_elements(By.CLASS_NAME, "cart_item"):
            item = {
                "name": row.find_element(By.CLASS_NAME, "inventory_item_name").text,
                "description": row.find_element(By.CLASS_NAME, "inventory_item_desc").text,
                "price": row.find_element(By.CLASS_NAME, "inventory_item_price").text,
            }
            logger.info(f"Overview item: {item['name']} {item['price']}")
            items.append(item)
        return items

    # clicks finish to place the order
    def finish(self):
        logger.info("Placing the order")
        self.click(self.FINISH_BUTTON)

    # reads the order confirmation message
    def confirmation_text(self):
        return self.text_of(self.CONFIRMATION)
