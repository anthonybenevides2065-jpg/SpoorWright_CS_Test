# Shared by every page object: it holds the driver, a logger and the picture-taking.
import os
import time
import logging
import traceback

from selenium.common.exceptions import StaleElementReferenceException, TimeoutException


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
        looked = []   # what the last look found, so a timeout can say why
        while True:
            looked = []
            for n, (by, value) in enumerate(locators):
                try:
                    found = driver.find_elements(by, value)
                except StaleElementReferenceException:
                    continue
                looked.append("%s %r: %d element(s)" % (by, value, len(found)))
                for el in found:
                    try:
                        looked.append("   shown=%s, text=%r, page text=%r" % (el.is_displayed(), " ".join(el.text.split())[:60], " ".join((el.get_attribute("textContent") or "").split())[:60]))
                    except StaleElementReferenceException:
                        pass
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
                raise TimeoutException("No locator matched (or it was not " + cond + "): " + ", ".join("%s %r" % l for l in locators)
                                       + ("; wanted text %r" % text if cond == "text" else "") + ". Last look: " + " | ".join(looked))
            time.sleep(0.25)
    finally:
        driver.implicitly_wait(IMPLICIT_WAIT)


SHOT_DIR = os.getenv("SCREENSHOT_DIR", "screenshots")
shot_count = 0   # shared by every page, so no two pictures have the same name


def take_screenshot(driver, label):
    # The page is given a moment to finish loading, then saved as its own file
    global shot_count
    for _ in range(50):
        if driver.execute_script("return document.readyState") == "complete":
            break
        time.sleep(0.2)
    shot_count += 1
    os.makedirs(SHOT_DIR, exist_ok=True)
    name = "%s_%02d_%s.png" % (time.strftime("%Y%m%d_%H%M%S"), shot_count, label)
    driver.save_screenshot(os.path.join(SHOT_DIR, name))
    logging.getLogger("screenshot").info("Screenshot saved: %s", name)


def log_failure(driver, error):
    # Writes down where the test stopped, so the log says which line and which page
    text = str(getattr(error, "msg", "") or error).strip().split("\n")[0] or "the check did not pass"
    logging.getLogger("failure").error("%s: %s", type(error).__name__, text)
    for frame in traceback.extract_tb(error.__traceback__):
        if "site-packages" in frame.filename:
            continue
        logging.getLogger("failure").error("    at %s line %d in %s: %s", os.path.relpath(frame.filename), frame.lineno, frame.name, (frame.line or "").strip())
    try:
        logging.getLogger("failure").error("    page: %s | %s", driver.current_url, driver.title)
        take_screenshot(driver, "failure")
        # The page as it was when the test stopped, to open in a browser or search for an element
        page_file = time.strftime("%Y%m%d_%H%M%S") + "_failure_page.html"
        os.makedirs(SHOT_DIR, exist_ok=True)
        with open(os.path.join(SHOT_DIR, page_file), "w", encoding="utf-8") as f:
            f.write(driver.page_source)
        logging.getLogger("failure").error("    page HTML saved: %s", page_file)
    except Exception as more:
        logging.getLogger("failure").error("    could not read the page after the error: %s", more)



class BasePage:
    URL = ""

    def __init__(self, driver):
        self.driver = driver
        self.log = logging.getLogger(type(self).__name__)

    def screenshot(self, label):
        take_screenshot(self.driver, label)
