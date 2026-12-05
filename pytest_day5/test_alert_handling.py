from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException, WebDriverException, NoSuchElementException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://the-internet.herokuapp.com/")
driver.implicitly_wait(10)
step =0
try:
    #First Alert Message Click and Accept
    alerts_page=driver.find_element(By.XPATH, "//a[@href='/javascript_alerts']")
    alerts_page.click()
    step = 1
    driver.find_element(By.CSS_SELECTOR, "li:nth-of-type(1) > button").click()
    wait = WebDriverWait(driver, 12)
    alert1=wait.until(EC.alert_is_present())
    test_alert1=alert1.text
    alert1.accept()

    #2nd Alert message click Cancel to dismiss
    step = 2
    # or XPath: (//button)[2]
    driver.find_element(By.CSS_SELECTOR, "li:nth-of-type(2) > button").click()
    wait = WebDriverWait(driver, 12)
    alert2 = wait.until(EC.alert_is_present())
    test_alert2 = alert2.text
    alert2.dismiss()


    #3rd alert, enter response and click OK
    # Need name for some features, it was grabbed with the selector tool as 'result'
    # or CSS selector: #result
    # or XPath: //*[@id='result']
    step = 3
    driver.find_element(By.CSS_SELECTOR, "li:nth-of-type(3) > button").click()
    wait = WebDriverWait(driver, 12)
    wait.until(EC.alert_is_present())
    alert3 = driver.switch_to.alert
    test_alert3=alert3.text
    step = 4
    alert3.send_keys("This is my Alert!")
    step = 5
    alert3.accept()
    driver.save_screenshot("alert3.png")  # fine now, the alert is closed
    result_text = driver.find_element(By.ID, "result").text
    assert result_text == "You entered: This is my Alert!"

    step = 6
    print("Results: \n Alert 1: ", test_alert1, "\n Alert 2: ", test_alert2, "\n Alert 3: ", test_alert3)


except StaleElementReferenceException:
    print("StaleElementReferenceException at Step: ", step)
except NoSuchElementException:
    print("NoSuchElementException at Step: ", step)
except WebDriverException:
    print("WebDriverException at Step: ", step)
except Exception as e:
    print(e, " Error at step: ", step)
finally:
    driver.quit()



