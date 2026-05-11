from urllib.parse import quote_plus

from selenium.webdriver.common.by import By

from config.config import STORE_URL
from pages.base_page import BasePage


class HomePage(BasePage):
    SEARCH_ICON = (
        By.XPATH,
        "//*[@id='shopify-section-sections--19850788765786__header']"
        "/sticky-header/header/div/details-modal/details/summary/span/svg[1]",
    )
    SEARCH_ICON_FALLBACK = (By.CSS_SELECTOR, "details-modal summary")
    SEARCH_INPUT = (By.ID, "Search-In-Modal")
    CART_ICON = (By.ID, "cart-icon-bubble")

    def open_search_modal(self) -> None:
        try:
            self.click(self.SEARCH_ICON)
        except Exception:
            self.click(self.SEARCH_ICON_FALLBACK)

    def search_for(self, term: str) -> None:
        base = STORE_URL.rstrip("/")
        self.driver.get(f"{base}/search?q={quote_plus(term)}")

    def open_cart(self) -> None:
        self.click(self.CART_ICON)
