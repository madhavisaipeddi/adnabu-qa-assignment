from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.config import DEFAULT_TIMEOUT


class BasePage:
    def __init__(self, driver: WebDriver, timeout: int = DEFAULT_TIMEOUT):
        self.driver = driver
        self.timeout = timeout

    def wait(self, timeout: int = None) -> WebDriverWait:
        return WebDriverWait(self.driver, timeout or self.timeout)

    def find_visible(self, locator) -> WebElement:
        return self.wait().until(EC.visibility_of_element_located(locator))

    def find_present(self, locator) -> WebElement:
        return self.wait().until(EC.presence_of_element_located(locator))

    def click(self, locator) -> None:
        self.wait().until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text: str, clear_first: bool = True) -> None:
        element = self.find_visible(locator)
        if clear_first:
            element.clear()
        element.send_keys(text)

    def is_visible(self, locator, timeout: int = 5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except Exception:
            return False

    def text_of(self, locator) -> str:
        return self.find_visible(locator).text.strip()
