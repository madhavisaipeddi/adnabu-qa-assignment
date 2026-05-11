# AdNabu QA Engineer Assignment

Selenium + pytest automation for the AdNabuTestStore Shopify storefront.
Covers the scenario: **search for a product → open the product → add it to the cart → assert it is present in the cart**.

The full set of manual test cases lives in [`TestCases.md`](TestCases.md).

---

## Tech Stack

- Python 3.10+
- Selenium 4
- pytest + pytest-html
- webdriver-manager (auto-downloads the matching ChromeDriver)
- Google Chrome (latest stable)

---

## Project Structure

```
adnabu-qa-assignment/
├── config/
│   └── config.py              # URL, password, timeouts, default search term
├── pages/                     # Page Object Model
│   ├── base_page.py
│   ├── home_page.py
│   ├── search_results_page.py
│   ├── product_page.py
│   └── cart_page.py
├── tests/
│   └── test_search_add_to_cart.py
├── utils/
│   └── driver_factory.py      # Chrome driver builder
├── reports/                   # HTML report output
├── conftest.py                # pytest fixture: driver + storefront unlock
├── pytest.ini
├── requirements.txt
├── TestCases.md               # 6 manual test cases
└── README.md
```

---

## Setup

```bash
# 1. Clone
git clone https://github.com/<your-user>/adnabu-qa-assignment.git
cd adnabu-qa-assignment

# 2. Create virtual environment
python -m venv venv

# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

ChromeDriver is downloaded automatically on first run by `webdriver-manager`.
You just need Google Chrome installed.

---

## How to Run

```bash
pytest
```

The command above:
- Discovers tests under `tests/`
- Opens Chrome, navigates to the store, auto-unlocks the password page
- Runs `test_search_and_add_product_to_cart`
- Writes a self-contained HTML report to `reports/report.html`

Open `reports/report.html` in any browser to view the result.

To run headless:
```bash
# Toggle headless=True in utils/driver_factory.py, or set env-style flag of your choice.
```

---

## What the Test Does

`tests/test_search_add_to_cart.py`:

1. Loads the store URL (with auto password unlock if the splash page is shown).
2. Opens the header search modal and searches for the configured term (`Selling Plans Ski Wax`).
3. Asserts the results list is non-empty.
4. Opens the first result.
5. Reads the product title.
6. Clicks **Add to Cart** and waits for the cart drawer line item.
7. Asserts the cart contains an item whose title matches the product just opened.

No `time.sleep()` is used anywhere — only `WebDriverWait` + `expected_conditions`.

---

## Design Notes

- **Page Object Model** — each page exposes intent-revealing methods (`search_for`, `open_first_result`, `click_add_to_cart`, `contains_product`). Tests never touch raw locators.
- **Robust locators** — preferred order: stable `id` → semantic CSS (e.g. `button[name='add']`) → captured Shopify XPath as fallback. Each page object has fallback logic so the test does not break if Shopify rotates a template ID.
- **Single fixture** — `conftest.py::driver` is the only fixture; it sets up the driver, loads the URL, unlocks the password page if present, and tears the driver down after the test.
- **Reports** — `pytest-html` self-contained HTML in `reports/report.html`, committed to the repo for the reviewer.

---

## Submission Checklist

- [x] 6 test cases written (`TestCases.md`)
- [x] Automated test scenario implemented
- [x] No hardcoded sleeps — only explicit waits
- [x] Readable, modular code (POM)
- [x] HTML report generated under `reports/`
- [x] Public GitHub repo
- [ ] Email link to `hr@adnabu.com`
