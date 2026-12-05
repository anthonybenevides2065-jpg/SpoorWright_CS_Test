import os
import logging
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

# browsers to run, edge by default
# to run more than one, set BROWSERS=edge,chrome,firefox (no spaces)
# decided to stay with chrome do to issues I'm having with Edge
#BROWSERS = os.environ.get("BROWSERS", "edge").split(",")
#BROWSERS = os.environ.get("BROWSERS", "firefox").split(",")
BROWSERS = os.environ.get("BROWSERS", "chrome").split(",")

# send the log lines to a file in the reports folder
os.makedirs("reports", exist_ok=True)
logging.basicConfig(
    filename="reports/run.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

@pytest.fixture(params=BROWSERS)
def driver(request):
    # request.param is the browser name for this run
    if request.param == "edge":
        edge_options = EdgeOptions()
        #edge_options.add_argument("--headless=new") #newer edge
        edge_options.add_argument("--disable-dev-shm-usage")
        drv = webdriver.Edge(options=edge_options)
    elif request.param == "chrome":
        options = Options()
        #options.add_argument("--headless=new") #newer chrome
        #options.add_argument("--no-sandbox") #codespace /docker run Chrome as root
        #root
        options.add_argument("--disable-dev-shm-usage") #avoids small -/dev/shm crash in containers
        # containers
        drv = webdriver.Chrome(options=options)
    elif request.param == "firefox":
        drv = webdriver.Firefox(options=FirefoxOptions())
    else:
        raise ValueError("Unknown browser: " + request.param)
    drv.maximize_window()
    yield drv
    drv.quit()
@pytest.fixture
def base_url():
    return "https://shop.qaautomationlabs.com/"
