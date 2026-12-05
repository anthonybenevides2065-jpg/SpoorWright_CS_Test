import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException, NoSuchElementException, WebDriverException


#Driver Page assignment and Setup
driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(10)

# Main
try:
    # goto Web Page
    driver.get("https://parabank.parasoft.com/parabank/register.htm")
    # enter elements using different CSS returned element options
    first_name=driver.find_element(By.CSS_SELECTOR, "#customer\\.firstName")
    last_name=driver.find_element(By.CSS_SELECTOR, "input[name='customer.lastName']")
    street=driver.find_element(By.CSS_SELECTOR, "input#customer\\.address\\.street")
    city=driver.find_element(By.CSS_SELECTOR, "input[name='customer.address.city']")
    state_st=driver.find_element(By.CSS_SELECTOR, "input#customer\\.address\\.state")
    first_name.send_keys("Clancy")
    last_name.send_keys("Brown")
    street.send_keys("167 Denver Street")
    city.send_keys("South Town")
    state_st.send_keys("GA")


    assert first_name.get_attribute("value") == "Clancy"
    print("Success: ", first_name)
    assert last_name.get_attribute("value") == "Brown"
    print("Success: ", last_name)
    assert street.get_attribute("value")=="167 Denver Street"
    print("Success: ", street)
    assert city.get_attribute("value")=="South Town"
    print("Success: ", city)
    assert state_st.get_attribute("value")=="GA"
    print("Success: ", state_st)
    # Prepare for XPath check same elements
    time.sleep(2)
    first_name.clear()
    last_name.clear()
    street.clear()
    city.clear()
    state_st.clear()
    driver.refresh()
    #Run Xpath Selector tests
    first_name=driver.find_element(By.XPATH, "//*[@id='customer.firstName']")
    last_name=driver.find_element(By.XPATH, "//input[@id='customer.lastName']")
    street=driver.find_element(By.CSS_SELECTOR, "input[name='customer.address.street']")
    city=driver.find_element(By.XPATH, "/html/body/div[1]/div[3]/div[2]/form/table/tbody/tr[4]/td[2]/input")
    state_st=driver.find_element(By.XPATH, "(//input[@type='text'])[6]")
    first_name.send_keys("Mel")
    last_name.send_keys("Brooks")
    street.send_keys("1313 Mockingbird Lane")
    city.send_keys("Scaresville")
    state_st.send_keys("NJ")
    assert first_name.get_attribute("value") == "Mel"
    print("Success: ", first_name)
    assert last_name.get_attribute("value") == "Brooks"
    print("Success: ", first_name)
    assert street.get_attribute("value") == "1313 Mockingbird Lane"
    print("Success: ", first_name)
    assert city.get_attribute("value") == "Scaresville"
    print("Success: ", first_name)
    assert state_st.get_attribute("value") == "NJ"
    print("Success: ", first_name)
    print("ALL PASS")
#Expected Exceptions
except StaleElementReferenceException:
    print("Failure Stale reference")
except NoSuchElementException:
    print("Failure NoSuchElementException")
except WebDriverException:
    print("Failure WebDriverException")
#All other Exceptions
except Exception as e:
    print("Failure: ", e, " ", str(e))
# Quit
finally:
    driver.quit()





