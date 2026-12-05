#Imports
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait



driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.demoblaze.com/")

try:
    click_btn = WebDriverWait(driver, 4).until(
        EC.element_to_be_clickable((By.XPATH, "(//a[@class='hrefch'])[1]")))
    click_btn.click()
    print("Check 1")
    time.sleep(3)
    driver.back()
except:
    pass
try:
    click_btn = WebDriverWait(driver, 4).until(
        EC.element_to_be_clickable((By.XPATH, "(//a[@class='hrefch'])")))
    click_btn.click()
    print("Check 2")
    time.sleep(3)
    driver.back()
except:
    pass
try:
    click_btn = WebDriverWait(driver, 4).until(
        EC.element_to_be_clickable(By.CSS_SELECTOR, "a[href='prod.html?idp_=1']"))  # "(//a[@class='hrefch'])"[1]))
    click_btn.click()
    print("Check 3 CSS 1")
    time.sleep(3)
    driver.back()
except:
    pass
try:
    click_btn = WebDriverWait(driver, 4).until(
        EC.element_to_be_clickable(By.CSS_SELECTOR, "a[href='prod.html?idp_=1']")[1])   #"(//a[@class='hrefch'])"[1]))
    click_btn.click()
    print("Check 3CSS 2")
    time.sleep(3)
    driver.back()
except:
    pass
try:
    click_btn = WebDriverWait(driver, 4).until(
        EC.element_to_be_clickable(By.CSS_SELECTOR, "#tbodyid > div:nth-child(1) > div > div > h4 > a"))
    click_btn.click()
    print("Check 4")
    time.sleep(3)
    driver.back()
    click_btn= driver.find_element(By.CSS_SELECTOR,
                        "div.col-lg-4.col-md-6.mb-4:nth-of-type(1) > div.card.h-100 > div.card-block > h4.card-title > a.hrefch")
    click_btn.click()
    print("Check 4")
    time.sleep(3)
    driver.back()
except:
    print("FAIL Check 4")
    pass
try:
    click_btn = WebDriverWait(driver, 4).until(
        EC.element_to_be_clickable(By.CSS_SELECTOR, "body > div:nth-child(6) > div:nth-child(1) > div:nth-child(2) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(2) > h4:nth-child(1) > a:nth-child(1)"))
    click_btn.click()
    print("Check 5")
    time.sleep(3)
    driver.back()
except:
    print("FAIL Check 5")
    pass
finally:
    driver


