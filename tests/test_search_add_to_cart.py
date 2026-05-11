import time

from config.config import (
    IN_STOCK_EXPECTED_HANDLE,
    IN_STOCK_SEARCH_TERM,
    OUT_OF_STOCK_EXPECTED_HANDLE,
    OUT_OF_STOCK_SEARCH_TERM,
)
from pages.cart_page import CartPage
from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.search_results_page import SearchResultsPage

VISUAL_PAUSE_SECONDS = 10


def test_in_stock_product_can_be_searched_and_added_to_cart(driver):
    """Positive scenario: search → open in-stock product → add to cart → assert in cart."""
    home = HomePage(driver)
    home.search_for(IN_STOCK_SEARCH_TERM)

    results = SearchResultsPage(driver)
    assert results.result_count() > 0, f"No results for '{IN_STOCK_SEARCH_TERM}'"
    selected = results.open_result_by_handle(IN_STOCK_EXPECTED_HANDLE)

    product = ProductPage(driver)
    assert not product.is_sold_out(), (
        f"Expected '{selected['handle']}' to be in stock but PDP reports sold out"
    )
    product.click_add_to_cart()
    product.wait_for_cart_drawer_item()

    cart = CartPage(driver)
    assert cart.item_count() >= 1, "Cart drawer is empty after Add to Cart"
    assert cart.contains_product_handle(selected["handle"]), (
        f"Cart does not contain expected product handle '{selected['handle']}'"
    )

    time.sleep(VISUAL_PAUSE_SECONDS)


def test_out_of_stock_product_cannot_be_added_to_cart(driver):
    """Negative scenario: search → open out-of-stock product → assert Sold Out, no add to cart."""
    home = HomePage(driver)
    home.search_for(OUT_OF_STOCK_SEARCH_TERM)

    results = SearchResultsPage(driver)
    assert results.result_count() > 0, f"No results for '{OUT_OF_STOCK_SEARCH_TERM}'"
    selected = results.open_result_by_handle(OUT_OF_STOCK_EXPECTED_HANDLE)

    product = ProductPage(driver)
    assert product.is_sold_out(), (
        f"Expected '{selected['handle']}' to be sold out but PDP shows the product as buyable. "
        f"Button text: '{product.add_to_cart_button_text()}'"
    )

    time.sleep(VISUAL_PAUSE_SECONDS)
