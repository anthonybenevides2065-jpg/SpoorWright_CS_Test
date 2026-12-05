import time
from xml.etree import ElementInclude

from selenium import webdriver
from selenium.webdriver.common.by import By
import selenium.webdriver.support.expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import unittest #can run as unit test via terminal

class Login(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.driver=webdriver.Chrome()
        cls.driver.implicitly_wait(10)
        cls.driver.maximize_window()



    def test_login_valid(self):
    #test data
    # Username : Admin
    # Password : admin123
        self.driver.get("https://opensource-demo.orangehtmlive.com")
        wait = WebDriverWait(self.driver, 10)
        try:
            self.driver.find_element(By.NAME, "username").send_keys("Admin")
            self.driver.find_element(By.NAME, "password").send_keys("admin123")
            wait_click=self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
            time.sleep(2)
            wait_click.click()
        except Exception as e:
            print(e)
    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()
        print("Test Finished")

if __name__ == '__main__':
    unittest.main()