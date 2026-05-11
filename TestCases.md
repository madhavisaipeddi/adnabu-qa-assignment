# Test Cases — AdNabuTestStore

**App under test:** https://adnabu-store-assignment1.myshopify.com/
**Store password:** `AdNabuQA`
**Author:** Mohan Krishna
**Date:** 2026-05-11

---

## a) Product Search

| TC ID | Title | Type | Steps | Test Data | Expected Result | Priority |
|-------|-------|------|-------|-----------|-----------------|----------|
| TC-S-01 | Search returns matching products for a valid keyword | Positive | 1. Open store and unlock with password. 2. Click search icon in header. 3. Type a valid product keyword. 4. Press Enter. | `Ski Wax` | **Search results page lists at least one product whose title contains the keyword. No error is shown.** | High |
| TC-S-02 | Search shows empty-state for a non-existent keyword | Negative | 1. Open search modal. 2. Type a random string that no product matches. 3. Press Enter. | `zzqx12345xyz` | **Page renders a "No results" / empty state message and no product cards are displayed.** | High |
| TC-S-03 | Search handles oversized / special-character input gracefully (Edge) | Edge | 1. Open search modal. 2. Paste a 500-character random alphanumeric + special chars string. 3. Press Enter. | `' OR 1=1 --` and `a` * 500 | **App does not crash, no 5xx error, no JS console error; either an empty state or sanitised result is shown.** | Medium |

## b) Add to Cart

| TC ID | Title | Type | Steps | Test Data | Expected Result | Priority |
|-------|-------|------|-------|-----------|-----------------|----------|
| TC-C-01 | Add a valid product to cart from the PDP | Positive | 1. Open a product detail page. 2. Click "Add to Cart". | qty = 1 | **Cart drawer opens, cart icon bubble shows count = 1, the added product name and correct unit price appear as a line item.** | High |
| TC-C-02 | Add to Cart rejects non-positive quantity | Negative | 1. Open a PDP. 2. Set quantity to `0` (or paste `-1`). 3. Click "Add to Cart". | qty = `0`, `-1` | **Add to Cart button is disabled OR an inline validation error is shown; cart count does NOT change.** | High |
| TC-C-03 | Add to Cart respects available stock (Edge) | Edge | 1. Open a PDP for a product with limited stock. 2. Set quantity above available stock. 3. Click "Add to Cart". | qty = `9999` | **Either the quantity is capped at the available stock with a clear message, OR the action is blocked with an "insufficient stock" error. Cart never exceeds available stock.** | Medium |

---

### Notes
- All cases assume the storefront password page has been unlocked with `AdNabuQA`.
- "Cart count" refers to the badge on the header cart icon (`#cart-icon-bubble`).
- The automated scenario in this repo covers **TC-C-01** end-to-end (search → open product → add to cart → assert).
