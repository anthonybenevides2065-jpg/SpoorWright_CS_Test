import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')

    drv = webdriver.Chrome(options=options)
    yield drv
    drv.close()

@pytest.fixture
def base_url ():
    return '"https://the-internet.herokuapp.com/"'

@pytest.fixture
def alt_url ():
    return 'https://www.demoblaze.com/'

