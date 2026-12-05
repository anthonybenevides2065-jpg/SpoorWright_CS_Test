import csv
import logging
import pytest
from presentation.pages.login_page import LoginPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logger = logging.getLogger("uss_suite")

# reads username and password from the csv file
# the last row is the one that should log in, the others should fail
def load_logins():
    with open("data/login_data.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    logins = []
    for n, row in enumerate(rows):
        should_succeed = (n == len(rows) - 1)
        logins.append((row["username"], row["password"], should_succeed))
    return logins

@pytest.mark.parametrize("username,password,should_succeed", load_logins())
def test_login_from_csv(driver, username, password, should_succeed):

    # repr shows any leading or trailing spaces in the data
    logger.info(f"Login case: {username!r} / {password!r} / expect success {should_succeed}")

    try:
        login_page = LoginPage(driver)
        login_page.load()
        login_page.login(username, password)

        if should_succeed:
            # wait for the inventory page
            WebDriverWait(driver, 10).until(
                EC.url_contains("/inventory.html")
            )
            logger.info("PASS: login worked")
            assert "/inventory.html" in driver.current_url
        else:
            # a failed login stays on the login page and shows an error
            message = login_page.flash_message()
            logger.info(f"Error shown: {message}")
            assert "/inventory.html" not in driver.current_url
            logger.info("PASS: login was rejected")

    except Exception:
        logger.exception("Login case encountered an error")
        raise
