from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class SearchResultsPage(BasePage):
    RESULTS_CONTAINER = (
        By.CSS_SELECTOR,
        "#main-collection-product-grid, #product-grid, .template-search__results, main",
    )
    RESULT_CARDS = (
        By.CSS_SELECTOR,
        "#main-collection-product-grid a[href*='/products/'], "
        "#product-grid a[href*='/products/'], "
        ".card__heading a[href*='/products/'], "
        ".product-card a[href*='/products/']",
    )
    NO_RESULTS_MESSAGE = (
        By.CSS_SELECTOR,
        ".template-search--empty, .collection--empty, .no-results",
    )

    def _visible_product_links(self):
        return [el for el in self.driver.find_elements(*self.RESULT_CARDS) if el.is_displayed()]

    def result_count(self) -> int:
        try:
            self.wait().until(EC.presence_of_element_located(self.RESULT_CARDS))
        except Exception:
            return 0
        return len(self._visible_product_links())

    def has_no_results(self) -> bool:
        return self.is_visible(self.NO_RESULTS_MESSAGE, timeout=5)

    def open_first_result(self) -> dict:
        self.wait().until(lambda d: len(self._visible_product_links()) > 0)
        first = self._visible_product_links()[0]
        href = first.get_attribute("href") or ""
        handle = href.split("/products/")[-1].split("?")[0].strip("/")
        name = (first.text or first.get_attribute("aria-label") or "").strip()
        first.click()
        return {"name": name, "handle": handle}

    def open_result_by_handle(self, handle: str) -> dict:
        def _find(_):
            for link in self._visible_product_links():
                if handle in (link.get_attribute("href") or ""):
                    return link
            return False

        target = self.wait().until(_find)
        href = target.get_attribute("href") or ""
        name = (target.text or target.get_attribute("aria-label") or "").strip()
        target.click()
        return {"name": name, "handle": handle, "href": href}
