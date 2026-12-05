import logging
from selenium.webdriver.common.by import By

from presentation.pages.base_page import BasePage

logger = logging.getLogger("uss_suite")

class InventoryPage(BasePage):

    CART_LINK = (By.CLASS_NAME, 'shopping_cart_link')

    # adds one product, product_id looks like sauce-labs-backpack
    def add_to_cart(self, product_id):
        logger.info(f"Adding {product_id} to the cart")
        self.click((By.ID, "add-to-cart-" + product_id))
        return self

    # opens the cart
    def open_cart(self):
        logger.info("Opening the cart")
        self.click(self.CART_LINK)
