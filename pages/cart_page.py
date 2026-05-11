from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEMS = (By.CSS_SELECTOR, "[id^='CartDrawer-Item-'], .cart-item")
    CART_ITEM_TITLES = (
        By.CSS_SELECTOR,
        "[id^='CartDrawer-Item-'] .cart-item__name, .cart-item__details a, .cart-item__name",
    )
    INCREASE_QTY = (
        By.XPATH,
        "//*[@id='CartDrawer-Item-1']/td[4]/div[1]/quantity-input/button[2]",
    )
    DECREASE_QTY = (
        By.XPATH,
        "//*[@id='CartDrawer-Item-1']/td[4]/div[1]/quantity-input/button[1]",
    )

    def item_count(self) -> int:
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def contains_product(self, product_name: str) -> bool:
        titles = self.driver.find_elements(*self.CART_ITEM_TITLES)
        product_lower = product_name.lower()
        return any(product_lower in (t.text or "").strip().lower() for t in titles)

    def contains_product_handle(self, handle: str) -> bool:
        links = self.driver.find_elements(
            By.CSS_SELECTOR,
            "[id^='CartDrawer-Item-'] a[href*='/products/'], .cart-item a[href*='/products/']",
        )
        return any(handle in (a.get_attribute("href") or "") for a in links)

    def increase_quantity(self) -> None:
        self.click(self.INCREASE_QTY)

    def decrease_quantity(self) -> None:
        self.click(self.DECREASE_QTY)
