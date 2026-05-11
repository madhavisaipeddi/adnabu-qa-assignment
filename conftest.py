import pytest
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.config import DEFAULT_TIMEOUT, STORE_PASSWORD, STORE_URL
from utils.driver_factory import build_chrome_driver


def _unlock_storefront_if_needed(driver):
    try:
        password_input = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input[name='password']"))
        )
        password_input.send_keys(STORE_PASSWORD)
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        WebDriverWait(driver, DEFAULT_TIMEOUT).until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, "input[name='password']"))
        )
    except (TimeoutException, NoSuchElementException):
        pass


@pytest.fixture
def driver():
    driver = build_chrome_driver(headless=False)
    driver.get(STORE_URL)
    _unlock_storefront_if_needed(driver)
    yield driver
    driver.quit()
