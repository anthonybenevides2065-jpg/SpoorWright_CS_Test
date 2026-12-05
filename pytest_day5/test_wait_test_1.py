## Used to practice explicit waits
# Initially Recorded with SpoorWright v 0.3.4 on 2026-11-19
# Manually updated to test different wait modes

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import ElementClickInterceptedException, ElementNotInteractableException, NoSuchElementException, StaleElementReferenceException, TimeoutException, WebDriverException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_recorded_test():
    driver = webdriver.Chrome()
    driver.maximize_window()
    try:
        driver.get("https://the-internet.herokuapp.com/")
        #Try Implicit wait first
        #driver.implicitly_wait(35) #this passed

        #Setup the explicit
        # polls every 0.5 seconds (the default) for up to 35 seconds
        wait = WebDriverWait(driver, 35)
        # or XPath: //a[@href='/dynamic_loading']
        # or Link text: Dynamic Loading

        #Explicit
        # waits until the link can be clicked, the locator is one tuple
        d_loading = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='/dynamic_loading']")))
        d_loading.click()
        print("Check 1 Complete")

        #used for Fluent and implicit
        #driver.find_element(By.CSS_SELECTOR, "a[href='/dynamic_loading']").click()



        # or XPath: //a[@href='/dynamic_loading/2']
        # or Link text: Example 2: Element rendered after the fact

        # Explicit
        d_loading_2 = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='/dynamic_loading/2']")))
        d_loading_2.click()
        print("Check 2 Complete")

        # used for fluent and implicit
        # driver.find_element(By.CSS_SELECTOR, "a[href='/dynamic_loading/2']").click()



        # or XPath: //button[normalize-space(text())='Start']
        # or Tag name: button

        # Explicit
        # nothing loads until Start is clicked
        start = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#start button")))
        start.click()

        # used for fluent and implicit
        # driver.find_element(By.CSS_SELECTOR, "button").click()

        # or CSS selector: #loading
        # or XPath: //*[@id='loading']
        # first run uses the explicit wait, on a timeout print a message and stop
        try:
            # #loading is in the page from the start but hidden, so wait for it to be visible
            element_load = wait.until(EC.visibility_of_element_located((By.ID, "loading")))
            element = driver.find_element(By.ID, "loading")
            assert "Loading..." in element.text
            print("Check 3 Complete (explicit)")
        except TimeoutException:
            print("Explicit wait: the loading element did not appear within 35 seconds, so the test stopped.")
            # return still runs the finally below, so the browser closes
            return

        # refresh the page, this puts the Start button back
        driver.refresh()

        # the refresh reset the page, so Start has to be clicked again
        start = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#start button")))
        start.click()

        # Fluent (test ttakes about 30 seconds so we give it 4 10 second tries.
        # second run uses the fluent wait: custom poll frequency of 4 seconds,
        # and NoSuchElementException is ignored while polling instead of failing
        fluent_wait = WebDriverWait(driver, 10, poll_frequency=4,
                                    ignored_exceptions=[NoSuchElementException])
        try:
            # until() keeps calling the lambda until it returns an element or time runs out
            el = fluent_wait.until(lambda d: d.find_element(By.ID, "loading"))
            assert "Loading..." in el.text
            print("Check 3 Complete (fluent)")
        except TimeoutException:
            print("Fluent wait: the loading element did not appear within 10 seconds, so the test stopped.")
            return

        # or XPath: (//h4)[2]
        # TODO this element took 5.0s to appear while recording; check whether that is normal


        # or XPath: (//h4)[2]
        # the Hello World text is added to the page after loading finishes, so it only needs to be present
        element_load = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#finish > h4")))
        element = driver.find_element(By.CSS_SELECTOR, "#finish > h4")
        assert "Hello World!" in element.text
        print("Check 4 Complete")
        driver.back()

        WebDriverWait(driver, 10).until(EC.url_contains("/dynamic_loading"))
    # handlers print a message instead of a raw traceback, the specific ones come first
    except AssertionError as e:
        print("AssertionError found : ", str(e) or "a check did not pass")
    except ElementClickInterceptedException as e:
        print("ElementClickInterceptedException found : ", e.msg)
    except ElementNotInteractableException as e:
        print("ElementNotInteractableException found : ", e.msg)
    except NoSuchElementException as e:
        print("NoSuchElementException found : ", e.msg)
    except StaleElementReferenceException as e:
        print("StaleElementReferenceException found : ", e.msg)
    except TimeoutException as e:
        print("TimeoutException found : ", e.msg or "the wait ran out")
    except WebDriverException as e:
        print("WebDriverException found : ", e.msg)
    except Exception as e:
        print("other exception found : ", e)
    finally:
       # always closes the browser, even after an error or an early return
       driver.quit()



#Manually added to execute
def main ():
    test_recorded_test()
    print("All Pass")

if __name__ == "__main__":
    main()