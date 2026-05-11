from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class ProductPage(BasePage):
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button[name='add']")
    ADD_TO_CART_FALLBACK = (
        By.XPATH,
        "//*[@id='ProductSubmitButton-template--19850788667482__main']",
    )
    PRODUCT_TITLE = (By.CSS_SELECTOR, ".product__title, h1")
    CART_DRAWER_ITEM = (
        By.CSS_SELECTOR,
        "#CartDrawer .cart-item, [id^='CartDrawer-Item-']",
    )

    def get_product_title(self) -> str:
        return self.text_of(self.PRODUCT_TITLE)

    def _add_button(self):
        try:
            return self.find_present(self.ADD_TO_CART_BUTTON)
        except Exception:
            return self.find_present(self.ADD_TO_CART_FALLBACK)

    def add_to_cart_button_text(self) -> str:
        return (self._add_button().text or "").strip()

    def is_add_to_cart_disabled(self) -> bool:
        button = self._add_button()
        return not button.is_enabled() or button.get_attribute("disabled") is not None

    def is_sold_out(self) -> bool:
        text = self.add_to_cart_button_text().lower()
        return self.is_add_to_cart_disabled() or "sold out" in text or "unavailable" in text

    def click_add_to_cart(self) -> None:
        try:
            self.click(self.ADD_TO_CART_BUTTON)
        except Exception:
            self.click(self.ADD_TO_CART_FALLBACK)

    def wait_for_cart_drawer_item(self) -> None:
        self.wait().until(EC.presence_of_element_located(self.CART_DRAWER_ITEM))
