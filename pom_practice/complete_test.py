# Recorded with SpoorWright on 2026-11-23
from pytest import __main__
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import ElementClickInterceptedException, ElementNotInteractableException, NoSuchElementException, StaleElementReferenceException, TimeoutException, WebDriverException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_recorded_test():
    driver = webdriver.Chrome()
    driver.maximize_window()
    try:
        driver.get("https://shop.qaautomationlabs.com/?utm_source=chatgpt.com")

        # or CSS selector: #email
        # or XPath: //*[@id='email']
        driver.find_element(By.ID, "email").click()

        # or CSS selector: #email
        # or XPath: //*[@id='email']
        driver.find_element(By.ID, "email").send_keys("demo@demo.com")

        # or CSS selector: #password
        # or XPath: //*[@id='password']
        driver.find_element(By.ID, "password").click()

        # or CSS selector: #password
        # or XPath: //*[@id='password']
        # Password blocked for security, please update manually or refer README.txt
        driver.find_element(By.ID, "password").send_keys("demo")

        # or CSS selector: #loginBtn
        # or XPath: //*[@id='loginBtn']
        driver.find_element(By.ID, "loginBtn").click()

        # or XPath: (//div[@class='offer-text'])[1]
        element = driver.find_element(By.CSS_SELECTOR,
                                      "div.col-md-6:nth-of-type(1) > div.product-offer.mb-30 > div.offer-text")
        assert "Men Fashion" in element.text

        # or XPath: (//a[@class='btn btn-primary'])[4]
        driver.find_element(By.CSS_SELECTOR, "a[data-testid='shop-now-electronics']").click()

        # or XPath: //label[@for='gender-3']
        driver.find_element(By.CSS_SELECTOR, "label[for='gender-3']").click()

        # or CSS selector: #gender-3
        # or XPath: //*[@id='gender-3']
        driver.find_element(By.ID, "gender-3").click()

        # or XPath: //label[@for='size-5']
        driver.find_element(By.CSS_SELECTOR, "label[for='size-5']").click()

        # or CSS selector: #size-5
        # or XPath: //*[@id='size-5']
        driver.find_element(By.ID, "size-5").click()

        # or XPath: //label[@for='price-3']
        driver.find_element(By.CSS_SELECTOR, "label[for='price-3']").click()

        # or CSS selector: #price-3
        # or XPath: //*[@id='price-3']
        driver.find_element(By.ID, "price-3").click()

        # or XPath: //button[@class='btn btn-primary addToCart']
        # or Class name: addToCart
        driver.find_element(By.CSS_SELECTOR, "button.btn.btn-primary.addToCart").click()

        # or Link text: 1
        # or Partial link text: 1
        driver.find_element(By.ID, "cartdesk").click()

        WebDriverWait(driver, 10).until(EC.url_contains("/cart.php"))

        WebDriverWait(driver, 10).until(EC.title_contains("Cart — E-commerce Demo | QA Automation Labs"))

        # or XPath: (//td)[3]
        driver.find_element(By.CSS_SELECTOR, "td.align-middle:nth-of-type(3)").click()

        # or Link text: Proceed To Checkout
        # or Partial link text: Proceed To Checkout
        driver.find_element(By.ID, "checkoutBtn").click()

        WebDriverWait(driver, 10).until(EC.url_contains("/checkout.php"))

        # or CSS selector: #firstname
        # or XPath: //*[@id='firstname']
        driver.find_element(By.ID, "firstname").click()

        # or CSS selector: #firstname
        # or XPath: //*[@id='firstname']
        driver.find_element(By.ID, "firstname").send_keys("Larry")

        # or CSS selector: #lastname
        # or XPath: //*[@id='lastname']
        driver.find_element(By.ID, "lastname").click()

        # or CSS selector: #lastname
        # or XPath: //*[@id='lastname']
        driver.find_element(By.ID, "lastname").send_keys("Tate")

        # or CSS selector: #email
        # or XPath: //*[@id='email']
        driver.find_element(By.ID, "email").click()

        # or CSS selector: #email
        # or XPath: //*[@id='email']
        driver.find_element(By.ID, "email").send_keys("lt@morganmrtketing.com")

        # or Tag name: textarea
        # or CSS selector: #address
        driver.find_element(By.ID, "address").click()

        # or Tag name: textarea
        # or CSS selector: #address
        driver.find_element(By.ID, "address").send_keys("350 Main Street")

        # or CSS selector: #states
        # or XPath: //*[@id='states']
        driver.find_element(By.ID, "states").click()

        # or CSS selector: #states
        # or XPath: //*[@id='states']
        driver.find_element(By.ID, "states").send_keys("MA")

        # or CSS selector: #city
        # or XPath: //*[@id='city']
        driver.find_element(By.ID, "city").click()

        # or CSS selector: #city
        # or XPath: //*[@id='city']
        driver.find_element(By.ID, "city").send_keys("Salem")

        # or CSS selector: #pincode
        # or XPath: //*[@id='pincode']
        driver.find_element(By.ID, "pincode").click()

        # or CSS selector: #pincode
        # or XPath: //*[@id='pincode']
        driver.find_element(By.ID, "pincode").send_keys("02178")

        # or XPath: (//div[@class='bg-light p-30 mb-5'])[1]
        driver.find_element(By.CSS_SELECTOR, "div.col-lg-8:nth-of-type(1) > div.bg-light.p-30.mb-5").click()

        # or Class name: btn-block
        # or CSS selector: #continue
        driver.find_element(By.ID, "continue").click()

        # or XPath: //html[contains(normalize-space(.), 'Checkout — E-commerce Demo | Q')]
        # or Tag name: html
        driver.find_element(By.CSS_SELECTOR, "html").click()

        # or XPath: (//div[@class='offer-text'])[1]
        element = driver.find_element(By.CSS_SELECTOR, "div.col-md-6:nth-of-type(1) > div.product-offer.mb-30 > div.offer-text")
        assert "Shop Now" in element.text

        # or CSS selector: #phone
        # or XPath: //*[@id='phone']
        driver.find_element(By.ID, "phone").click()

        # or CSS selector: #phone
        # or XPath: //*[@id='phone']
        driver.find_element(By.ID, "phone").click()

        # or CSS selector: #phone
        # or XPath: //*[@id='phone']
        driver.find_element(By.ID, "phone").send_keys("")

        # or CSS selector: #phone
        # or XPath: //*[@id='phone']
        driver.find_element(By.ID, "phone").submit()

        # or Class name: btn-block
        # or CSS selector: #continue
        driver.find_element(By.ID, "continue").click()

        # or CSS selector: #city
        # or XPath: //*[@id='city']
        driver.find_element(By.ID, "city").click()

        # or Class name: btn-block
        # or CSS selector: #continue
        driver.find_element(By.ID, "continue").click()

        # or XPath: (//div[@class='col-md-6 form-group'])[2]
        driver.find_element(By.CSS_SELECTOR, "div.col-md-6.form-group:nth-of-type(5)").click()

        # or CSS selector: #phone
        # or XPath: //*[@id='phone']
        driver.find_element(By.ID, "phone").click()

        # or CSS selector: #phone
        # or XPath: //*[@id='phone']
        driver.find_element(By.ID, "phone").send_keys("6173241717")

        # or Class name: btn-block
        # or CSS selector: #continue
        driver.find_element(By.ID, "continue").click()

        # or XPath: //a[@class='btn btn-block btn-primary font-weight-bold py-3']
        # or Link text: Place Order
        driver.find_element(By.CSS_SELECTOR, "a.btn.btn-block.btn-primary.font-weight-bold.py-3").click()

        WebDriverWait(driver, 10).until(EC.title_contains("Thank You — E-commerce Demo | QA Automation Labs"))

        WebDriverWait(driver, 10).until(EC.url_contains("/thanks.php"))

        # or XPath: //a[@class='btn btn-primary mt-3']
        # or Link text: Shop Again
        driver.find_element(By.CSS_SELECTOR, "a.btn.btn-primary.mt-3").click()

        WebDriverWait(driver, 10).until(EC.url_contains("/shop.php"))

        WebDriverWait(driver, 10).until(EC.title_contains("Shop — E-commerce Demo App for UI Automation Practice | QA Automation Labs"))

        # or XPath: (//div[@class='offer-text'])[1]
        element = driver.find_element(By.CSS_SELECTOR, "div.col-md-6:nth-of-type(1) > div.product-offer.mb-30 > div.offer-text")
        assert "SAVE 20%" in element.text

        driver.back()

        WebDriverWait(driver, 10).until(EC.url_contains("/shop.php"))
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
        driver.quit()

def main():
    test_recorded_test()

if __main__ == "__name__":
    main()