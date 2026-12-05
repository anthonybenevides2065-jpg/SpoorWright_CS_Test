# Recorded with Selenium Locator Picker on 2026-11-18
#with healer option

from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException, NoSuchElementException, \
    WebDriverException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


# The seconds you pass to driver.implicitly_wait(...), if you use one. find_healed turns the implicit
# wait off while it looks, so that a locator that matches nothing is skipped at once, and then puts
# it back to this number.
IMPLICIT_WAIT = 0


def find_healed(driver, locators, seconds=0, cond="present", text=""):
    """Find an element by the recorded locator, or by a fallback recorded for it.

    locators: [(By.X, "value"), ...], the recorded one first. Prints HEALED when a fallback was used,
    so the line in this file can be updated. cond: present, visible, clickable or text."""
    driver.implicitly_wait(0)
    try:
        deadline = time.time() + seconds
        while True:
            for n, (by, value) in enumerate(locators):
                try:
                    found = driver.find_elements(by, value)
                except StaleElementReferenceException:
                    continue
                for el in found:
                    try:
                        ok = (cond == "present"
                              or (cond == "visible" and el.is_displayed())
                              or (cond == "clickable" and el.is_displayed() and el.is_enabled())
                              or (cond == "text" and text in " ".join(el.text.split())))
                    except StaleElementReferenceException:
                        ok = False
                    if ok:
                        if n:
                            print("HEALED: %s %r matched nothing; used %s %r" % (locators[0][0], locators[0][1], by, value))
                        return el
            if time.time() >= deadline:
                raise TimeoutException("No locator matched (or it was not " + cond + "): " + ", ".join("%s %r" % l for l in locators))
            time.sleep(0.25)
    finally:
        driver.implicitly_wait(IMPLICIT_WAIT)


def test_recorded_test():
    driver = webdriver.Chrome()
    driver.maximize_window()
    try:
        driver.get("https://the-internet.herokuapp.com/javascript_alerts")
        # or XPath: (//button)[1]
        find_healed(driver, [(By.CSS_SELECTOR, "li:nth-of-type(1) > button"), (By.XPATH, "(//button)[1]")]).click()
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        alert_text = alert.text
        alert.accept()
        assert alert_text == "I am a JS Alert", "assertAlert failed"
        # or CSS selector: #result
        # or XPath: //*[@id='result']
        # not self-healing: no other locator that reached it alone uses a different attribute
        WebDriverWait(driver, 10, ignored_exceptions=(StaleElementReferenceException,)).until(
            lambda d: any("You successfully clicked an alert" in " ".join(e.text.split()) for e in d.find_elements(By.ID, "result"))
        )
        # or XPath: (//button)[2]
        find_healed(driver, [(By.CSS_SELECTOR, "li:nth-of-type(2) > button"), (By.XPATH, "(//button)[2]")]).click()
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        assert alert.text == "I am a JS Confirm", "webdriverChooseCancelOnVisibleConfirmation failed"
        alert.dismiss()
        # or CSS selector: #result
        # or XPath: //*[@id='result']
        # not self-healing: no other locator that reached it alone uses a different attribute
        WebDriverWait(driver, 10, ignored_exceptions=(StaleElementReferenceException,)).until(
            lambda d: any("You clicked: Cancel" in " ".join(e.text.split()) for e in d.find_elements(By.ID, "result"))
        )
        # or XPath: (//button)[3]
        find_healed(driver, [(By.CSS_SELECTOR, "li:nth-of-type(3) > button"), (By.XPATH, "(//button)[3]")]).click()
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        assert alert.text == "I am a JS prompt", "webdriverAnswerOnVisiblePrompt failed"
        alert.send_keys("I am the Tester!!!")
        alert.accept()
        # or CSS selector: #result
        # or XPath: //*[@id='result']
        # not self-healing: no other locator that reached it alone uses a different attribute
        WebDriverWait(driver, 10, ignored_exceptions=(StaleElementReferenceException,)).until(
            lambda d: any("You entered: I am the Tester!!!" in " ".join(e.text.split()) for e in d.find_elements(By.ID, "result"))
        )
        driver.save_screenshot("screenshot_alert_Seltool.png")
        driver.back()
    # Exceptions manually Added
    except TimeoutException:
        print("Timed out")
    except NoSuchElementException:
        print("NoSuchElementException")
    except StaleElementReferenceException:
        print("StaleElementReferenceException")
    except WebDriverException:
        print("WebDriverException")
    except Exception as err:
        print("Other: " , err)
    finally:
        driver.quit()

#Manually added to execute
def main ():
    test_recorded_test()
    print("All Pass")

if __name__ == "__main__":
    main()
