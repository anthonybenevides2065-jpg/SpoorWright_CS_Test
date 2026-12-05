SWAG LABS PURCHASE TESTS
Selenium and pytest using the Page Object Model (POM)


PURPOSE
-------
Automated browser tests for the demo shop at https://www.saucedemo.com.
The main test logs in, adds items to the cart, checks out, and then writes
two things: a log of what happened and a CSV of what was purchased (name,
description and price).


FOLDER LAYOUT
-------------
web1\presentation\
    pytest.ini            pytest settings
    data\
        login_data.csv    usernames and passwords for the login test
    reports\              created on the first run
        run.log           log of everything that happens
        purchases_<browser>.csv    what was purchased
    pages\
        __init__.py
        conftest.py
        base_page.py
        login_page.py
        inventory_page.py
        checkout_page.py
        test_login.py
        test_login_data.py
        test_purchase.py


WHAT EACH FILE DOES
-------------------
File                    What it does
----------------------  ----------------------------------------------------
pytest.ini              Tells pytest where the tests are (pages), adds the
                        web1 folder to the import path so 'presentation'
                        can be found, and turns on -v -s automatically.

data\login_data.csv     Test data for test_login_data.py. First line is the
                        header: username,password. The last row is the only
                        login that should work.

conftest.py             Shared setup for every test. Starts the browser
                        (the 'driver'), closes it afterward, and sends log
                        messages to reports\run.log.

base_page.py            The parent class for all page files. Holds the
                        common actions: open a URL, click, type, and read
                        text. Each one waits for the element first.

login_page.py           The login page: locators for the username box,
                        password box, login button and error banner, plus
                        the actions that use them.

inventory_page.py       The product list page: add an item to the cart by
                        its id and open the cart. Not used by the current
                        tests, which click these items directly.

checkout_page.py        Holds two page classes. CartPage covers the cart
                        and CheckoutPage covers the buyer details, order
                        overview and confirmation.

test_login.py           Two tests that log in with a valid user, one
                        through the page file and one with raw locators.

test_login_data.py      Logs in once for each row of login_data.csv and
                        checks that each row works or is rejected.

test_purchase.py        The full purchase: log in, add five items, check the
                        cart, check out, read the overview, finish, confirm,
                        and save the CSV.


FUNCTIONS BY FILE
-----------------
conftest.py
    driver             Starts Chrome, Edge or Firefox for each test and
                       closes it when the test ends.
    base_url           Gives tests the shop address.

base_page.py  (class BasePage)
    __init__           Stores the driver and sets a 10 second wait.
    open               Goes to a URL.
    click              Waits until an element can be clicked, then clicks.
    type               Waits for a field, clears it and types the text.
    text_of            Waits for an element and returns its text.

login_page.py  (class LoginPage)
    load               Opens the login page.
    login              Types the username and password and clicks login.
    flash_message      Returns the text of the error banner.

inventory_page.py  (class InventoryPage)
    add_to_cart        Clicks the add button for one product id.
    open_cart          Clicks the cart icon.

checkout_page.py  (class CartPage)
    item_count         Returns how many items are in the cart.
    checkout           Clicks the checkout button.

checkout_page.py  (class CheckoutPage)
    enter_details      Fills in first name, last name and postal code, then
                       continues to the overview.
    read_items         Returns the name, description and price of every item
                       on the overview.
    finish             Clicks finish to place the order.
    confirmation_text  Returns the order confirmation message.

test_login.py
    test_valid_login   Logs in with standard_user and checks the product
                       page opens.
    test_login         The same check written with raw locators.

test_login_data.py
    load_logins        Reads login_data.csv. The last row is marked as the
                       one that should succeed.
    test_login_from_csv  Runs one login per row and checks the result.

test_purchase.py
    save_purchases     Writes the purchased items to a CSV file.
    test_purchase_items  Runs the whole purchase and checks each stage.


HOW TO RUN
----------
Open a terminal in the presentation folder (web1\presentation) with the
virtual environment active, then:

    pytest                  runs every test
    pytest -k purchase      runs only the purchase test
    pytest -k login         runs only the login tests

Always run from the presentation folder. The data and reports folders are
found relative to where pytest is started.

To pick a browser, set BROWSERS before running. Chrome is the default.
Example for PowerShell:

    $env:BROWSERS = "chrome,edge"
    pytest


OUTPUT
------
reports\run.log               Time-stamped log of each test and stage.
reports\purchases_<browser>.csv   Name, description and price of each item
                              bought, with the browser name in the file
                              name.


NOTES
-----
- Demo login: standard_user / secret_sauce (public demo account).
- Edit login_data.csv in Notepad or PyCharm, not Excel. Excel adds quotes
  around each line and the test can no longer read the header.
- The purchase test buys five fixed items and checks the cart holds exactly
  five. Change both the add-to-cart lines and that check to buy something
  different.
- Python packages needed: selenium and pytest. Selenium downloads the
  browser driver on its own, so the machine needs internet access.
