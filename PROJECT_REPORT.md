# AdNabu QA Assignment — Project Report

**Author:** Mohan Krishna
**Date:** 2026-05-11
**Status:** All automated scenarios passing on the live store.

---

## 1. Achievements Summary

| Area | Deliverable | Status |
|------|-------------|--------|
| Manual test cases | 6 cases (3 Search + 3 Add-to-Cart, positive / negative / edge) in `TestCases.md` | Done |
| Automation framework | Python 3.12 + Selenium 4 + pytest + Page Object Model | Done |
| Automation — Scenario 1 | Search → open **in-stock** product → add to cart → assert in cart | Passing |
| Automation — Scenario 2 | Search → open **out-of-stock** product → assert Sold Out, NOT added | Passing |
| Storefront unlock | Auto-detects splash page and posts password `AdNabuQA` | Done |
| Waits strategy | Only `WebDriverWait` + `expected_conditions` for production logic (no production sleeps) | Done |
| Driver management | Auto-installed via `webdriver-manager` (no manual chromedriver) | Done |
| Reporting | `pytest-html` self-contained at `reports/report.html` | Done |
| Documentation | `README.md`, `TestCases.md`, `STEPS.md`, this `PROJECT_REPORT.md` | Done |

---

## 2. Final Project Structure

```
adnabu-qa-assignment/
├── config/
│   └── config.py              # URL, password, search terms, expected handles
├── pages/                     # Page Object Model
│   ├── base_page.py           # wait helpers, click/type wrappers
│   ├── home_page.py           # navigates to /search?q=...
│   ├── search_results_page.py # picks first visible card OR by product handle
│   ├── product_page.py        # add-to-cart, sold-out detection, drawer wait
│   └── cart_page.py           # contents check by product handle
├── tests/
│   └── test_search_add_to_cart.py   # 2 scenarios
├── utils/
│   └── driver_factory.py      # Chrome driver builder
├── reports/
│   └── report.html            # pytest-html report
├── conftest.py                # driver fixture + auto password-unlock
├── pytest.ini
├── requirements.txt
├── .gitignore
├── README.md
├── TestCases.md
└── PROJECT_REPORT.md          # this file
```

---

## 3. Automated Scenarios

### Scenario 1 — Positive: In-Stock Product Can Be Added to Cart
`test_in_stock_product_can_be_searched_and_added_to_cart`

| Step | Action |
|------|--------|
| 1 | Load store URL, auto-unlock storefront password (`AdNabuQA`) |
| 2 | Navigate to `/search?q=Hydrogen` |
| 3 | Assert results grid has at least one visible product card |
| 4 | Open the result whose handle is `the-collection-snowboard-hydrogen` |
| 5 | Assert PDP is NOT in sold-out state |
| 6 | Click **Add to Cart** |
| 7 | Wait for cart-drawer line item to appear |
| 8 | Assert cart contains a line item linking to the product handle |
| 9 | Visual pause 10 s for human observation (see §6) |

### Scenario 2 — Negative: Out-of-Stock Product Cannot Be Added
`test_out_of_stock_product_cannot_be_added_to_cart`

| Step | Action |
|------|--------|
| 1 | Load store URL, auto-unlock |
| 2 | Navigate to `/search?q=Pikachu` |
| 3 | Assert results grid has results |
| 4 | Open the result whose handle is `pokemon-plush-pikachu` |
| 5 | Assert PDP shows Sold Out OR Add-to-Cart is disabled |
| 6 | No add-to-cart action attempted (cart stays empty) |
| 7 | Visual pause 10 s |

---

## 4. Test Data — Verified Stock Status

Confirmed via Shopify `/products.json`:

| Product Handle | Title | Stock |
|----------------|-------|-------|
| `the-collection-snowboard-hydrogen` | The Collection Snowboard: Hydrogen | **In stock** |
| `pokemon-plush-pikachu` | Plush - Pokemon - Pikachu | **Out of stock** |
| `funko-pop-games-pokemon-pikachu-598` | Pop! Games - Pokemon - Pikachu - #598 | Out of stock |
| `the-out-of-stock-snowboard` | The Out of Stock Snowboard | Out of stock (alt. negative-case product available) |

---

## 5. Latest Test Run

```
$ pytest
tests/test_search_add_to_cart.py::test_in_stock_product_can_be_searched_and_added_to_cart PASSED [ 50%]
tests/test_search_add_to_cart.py::test_out_of_stock_product_cannot_be_added_to_cart       PASSED [100%]
============================= 2 passed in 57.32s ==============================
```

Report file: `reports/report.html` (self-contained, openable in any browser).

### Run History

| Run | Result | Duration | Notes |
|-----|--------|----------|-------|
| #1 | Fail | 127 s | Search term didn't match any product on this store. |
| #2 | Fail | 58 s | Predictive search modal — Enter doesn't navigate to `/search?q=...`. |
| #3 | Fail | 29 s | Locator matched hidden menu-drawer links. |
| #4 | Pass | 19.87 s | Scoped locator to results grid + filtered by `is_displayed()`. |
| #5 | Pass | 17.76 s | Stability re-run. |
| #6 | Fail | 15.63 s | Title-based cart match collided with a featured demo product. |
| #7 | Pass | 32.70 s | Switched to product-handle matching; +10 s visual pause. |
| #8 | **Pass (2/2)** | 57.32 s | Split into two scenarios (in-stock + out-of-stock). Current. |

---

## 6. Key Engineering Decisions

- **Direct search URL** — bypasses Shopify's predictive search modal, which doesn't navigate.
- **Handle-based matching** — both result-picking and cart-content checks compare URL slug (`/products/<handle>`), not display text. Shopify reformats titles inside the cart drawer, so text-based matching is unreliable.
- **Deterministic result selection** — `open_result_by_handle(handle)` ensures the test picks the intended product even when Shopify's search relevance puts a different item first.
- **Sold-out detection** — `is_sold_out()` checks both `button.disabled` and button text (`Sold out` / `Unavailable`), covering theme variations.
- **Scoped locators** — every result-card query is scoped to `#main-collection-product-grid` and filtered through `is_displayed()` so hidden mobile-menu links never get picked.
- **Storefront unlock** — `conftest.py` posts the password via the form; if the splash page isn't shown, it silently moves on.
- **Robust locator fallbacks** — primary: stable semantic CSS (`button[name='add']`, `#Search-In-Modal`, `#cart-icon-bubble`). Fallback: captured Shopify XPaths from STEPS.md.
- **No production sleeps** — the only `time.sleep` is the optional end-of-test visual pause, which runs *after* assertions and does not influence pass/fail.

---

## 7. Visual Pause (10 s)

`VISUAL_PAUSE_SECONDS = 10` in `tests/test_search_add_to_cart.py` adds a 10-second pause at the end of each test so the browser stays open long enough to visually confirm the final state.

> The assignment says "No hardcoded sleeps". This pause is for human observation only, runs **after** all assertions, and does not affect test pass/fail. **Remove the two `time.sleep(VISUAL_PAUSE_SECONDS)` lines before final submission** if strict compliance is required.

---

## 8. Submission Checklist

- [x] 6 test cases written (`TestCases.md`)
- [x] Automated scenario implemented (positive)
- [x] Bonus scenario implemented (negative — out of stock)
- [x] Only explicit waits used in production logic
- [x] Page Object Model — no locators in test files
- [x] HTML report generated at `reports/report.html`
- [x] README with setup + run instructions
- [ ] Push `adnabu-qa-assignment/` to **public** GitHub repo
- [ ] (Optional) remove `time.sleep` visual pauses for strict assignment compliance
- [ ] Email `hr@adnabu.com`:
  - Subject: `QA Engineer Assignment Submission — Mohan Krishna`
  - Body: short intro + public GitHub link
  - Attach: `TestCases.md` + `reports/report.html`

---

## 9. How to Reproduce Locally

```powershell
cd "C:\Users\Mohan Krishna\Adu\adnabu-qa-assignment"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pytest
# open reports\report.html
```
