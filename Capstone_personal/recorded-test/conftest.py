import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


# Every test gets its own browser, which is closed when the test ends.
@pytest.fixture
def driver():
    options = Options()
    headless = True
    if headless:
        options.add_argument("--headless=new")
        # There is no screen to maximize to without a window, so it gets a desktop size
        options.add_argument("--window-size=1920,1080")
    drv = webdriver.Chrome(options=options)
    if not headless:
        drv.maximize_window()
    # The implicit wait is off on purpose: Selenium warns against mixing implicit and explicit waits,
    # and every wait in the generated tests is explicit.
    drv.implicitly_wait(0)
    yield drv
    drv.quit()
