# BUG_REPORT - Toolshop BUGGY

A defect counts when: green on PROD, red on BUGGY, evidence attached (trace or screenshot),
and you can say what was expected and what happened. Several red tests from one defect = one bug.

Run: Local test run on BUGGY, 2026-11-28, commit 91c7138

| Code | Feature | Title | Severity | Detected by |
|---|---|---|---|---|
| BUG-001 | Cart | Add to cart displays error toast instead of success | High | `tests/buoi4/test_b4_loose.py::test_b4_a_add_to_cart_shows_a_toast` |
| BUG-002 | Navigation | Contact menu item misspelled as 'Contakt' | Low | `tests/buoi4/test_b4_loose.py::test_b4_e_header_has_contact_and_search` |
| BUG-003 | Search API | Search for 'wrench' returns unrelated tools | High | `tests/buoi4/test_b4_loose.py::test_b4_g_search_api_finds_wrench` |
| BUG-004 | Search UI | Empty search state does not display 'no results' message | Medium | `tests/buoi4/test_b4_loose.py::test_b4_c_search_without_results_counts_zero` |
| BUG-005 | Authentication | Empty login submission fails to show validation error messages | Medium | `tests/buoi4/test_b4_loose.py::test_b4_d_login_empty_form_stays_on_login` |
| BUG-006 | Cart | Cart line price displays `$0.00` instead of unit price × quantity | High | `tests/buoi4/test_b4_loose.py::test_b4_b_cart_has_a_total` |

---

## BUG-001 - Add to cart displays error toast instead of success

- **Feature:** Cart / Add to cart
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open https://with-bugs.practicesoftwaretesting.com/#/
  2. Click on product "Combination Pliers" (navigates to `#/product/1`).
  3. Click button "Add to cart".
- **Expected:** Toast notification displays with text: "Product added to shopping cart."
- **Actual:** Toast notification displays error message: "Oeps, something went wrong."
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_a_add_to_cart_shows_a_toast`
- **Evidence:** `docs/screenshots/BUG-001.png`
- **Notes:** Cart total arithmetic in `test_b4_b_cart_has_a_total` is also impacted because item failed to add properly.

---

## BUG-002 - Contact menu item misspelled as 'Contakt' in header navigation

- **Feature:** Navigation / Header
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open https://with-bugs.practicesoftwaretesting.com/#/
  2. Inspect the top main navigation menu bar.
- **Expected:** Contact page link displays label "Contact".
- **Actual:** Contact page link displays label "Contakt".
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_e_header_has_contact_and_search`
- **Evidence:** `docs/screenshots/BUG-002.png`

---

## BUG-003 - Search API returns unrelated tools when querying 'wrench'

- **Feature:** Product Search API
- **Environment:** https://api-with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Send HTTP GET request to `https://api-with-bugs.practicesoftwaretesting.com/products/search?q=wrench`
  2. Parse JSON response and inspect product names in `data`.
- **Expected:** Only products containing 'wrench' in their name are returned (on PROD: `['Adjustable Wrench']`).
- **Actual:** Returns unrelated products: `['Adjustable Wrench', 'Angled Spanner', 'Phillips Screwdriver', 'Circular Saw']`.
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_g_search_api_finds_wrench`
- **Evidence:** API JSON response payload containing 'Phillips Screwdriver' and 'Circular Saw'.

---

## BUG-004 - Empty search state does not display 'no results' informational message

- **Feature:** Search UI
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open https://with-bugs.practicesoftwaretesting.com/#/
  2. Enter keyword `zzz-no-such-tool` into the search box.
  3. Click "Search" button.
- **Expected:** An informational message element with `data-test="no-results"` is displayed containing text: "There are no products found."
- **Actual:** The product grid is empty and no element with `data-test="no-results"` exists in the DOM.
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_c_search_without_results_counts_zero`
- **Evidence:** `docs/screenshots/BUG-004.png`

---

## BUG-005 - Empty login submission fails to show validation error messages

- **Feature:** Authentication / Login
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open https://with-bugs.practicesoftwaretesting.com/#/auth/login
  2. Leave email and password input fields empty.
  3. Click "Login" button.
- **Expected:** Field validation error messages appear: "Email is required" under email field and "Password is required" under password field.
- **Actual:** No validation error messages (`email-error`, `password-error`) are shown on the page.
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_d_login_empty_form_stays_on_login`
- **Evidence:** `docs/screenshots/BUG-005.png`

---

## BUG-006 - Cart line price displays $0.00 instead of unit price × quantity

- **Feature:** Cart / Checkout
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open https://with-bugs.practicesoftwaretesting.com/#/
  2. Open product "Combination Pliers" (`$14.15`).
  3. Set quantity to `2`, click "Add to cart", then navigate to cart (`#/checkout`).
- **Expected:** Line price displays `$28.30` (`$14.15 × 2`) and cart total equals `$28.30`.
- **Actual:** Line price displays `$0.00`.
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_b_cart_has_a_total`
- **Evidence:** `docs/screenshots/BUG-006.png`

---

## Phân loại các khác biệt không tính lỗi (Environment / Data differences)

- **Đường dẫn (Route):** PROD dùng `/auth/login`, BUGGY dùng `/#/auth/login` (xử lý qua biến `ROUTE_PREFIX=/#`).
- **Dữ liệu đăng ký người dùng:** PROD yêu cầu nested `address` object, BUGGY dùng flat fields `address`, `city`, `country`, `postcode` (xử lý trong fixture `register_user`).
- **Số lượng sản phẩm:** PROD có 50 sản phẩm, BUGGY có 26 sản phẩm (xử lý bằng assertion động, không so sánh số tuyệt đối).
- **API giỏ hàng:** PROD hỗ trợ `/carts`, BUGGY không có endpoint này.
- **Storage lưu token:** PROD lưu trong localStorage, BUGGY lưu trong sessionStorage.
