# BUG_REPORT - Toolshop BUGGY

A defect counts when: green on PROD, red on BUGGY, evidence attached (trace or screenshot),
and you can say what was expected and what happened. Several red tests from one defect = one bug.

BUGGY evidence: [GitHub Actions run 46410392706](https://github.com/hoanglean/toolshop-practice/actions/runs/46410392706/job/141819482495),
commit `4c71f2f`, plus screenshots from the public BUGGY environment. The same seven tests passed on public PROD at that commit.

| Code | Feature | Title | Severity | Detected by |
|---|---|---|---|---|
| BUG-001 | Cart | Add to cart displays error toast instead of success | High | `tests/buoi4/test_b4_loose.py::test_b4_a_add_to_cart_shows_a_toast` |
| BUG-002 | Navigation | Contact menu item misspelled as 'Contakt' | Low | `tests/buoi4/test_b4_loose.py::test_b4_e_header_has_contact_and_search` |
| BUG-003 | Search API | Search for 'wrench' returns unrelated tools | High | `tests/buoi4/test_b4_loose.py::test_b4_g_search_api_finds_wrench` |
| BUG-004 | Search UI | Empty search state does not display 'no results' message | Medium | `tests/buoi4/test_b4_loose.py::test_b4_c_search_without_results_counts_zero` |
| BUG-005 | Authentication | Empty login submission fails to show validation error messages | Medium | `tests/buoi4/test_b4_loose.py::test_b4_d_login_empty_form_stays_on_login` |
| BUG-006 | Cart | Cart line price displays `$0.00` instead of unit price × quantity | High | `tests/buoi4/test_b4_loose.py::test_b4_b_cart_has_a_total` |
| BUG-007 | Pagination | First page has more results in the API but no next control | Medium | `tests/buoi4/test_b4_loose.py::test_b4_f_home_lists_products` |

---

## BUG-001 - Add to cart displays error toast instead of success

- **Feature:** Cart / Add to cart
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open https://with-bugs.practicesoftwaretesting.com/#/
  2. Click on product "Combination Pliers".
  3. Click button "Add to cart".
- **Expected:** Toast notification displays with text: "Product added to shopping cart."
- **Actual:** Toast notification displays error message: "Oeps, something went wrong."
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_a_add_to_cart_shows_a_toast`
- **Evidence:** [Screenshot with the error toast](screenshots/BUG-006.png).
- **Notes:** The product is added despite the error toast. BUG-006 checks a separate issue in the displayed line price.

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
- **Evidence:** [Screenshot](screenshots/BUG-002.png).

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
- **Evidence:** [CI report screenshot for this test](screenshots/BUG-003.png).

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
- **Evidence:** [Screenshot](screenshots/BUG-004.png).

---

## BUG-005 - Empty login submission fails to show validation error messages

- **Feature:** Authentication / Login
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open https://with-bugs.practicesoftwaretesting.com/#/auth/login
  2. Leave email and password input fields empty.
  3. Click "Login" button.
- **Expected:** Field validation error messages appear: "Email is required" under email field and "Password is required" under password field.
- **Actual:** The page shows "Invalid email or password" instead of messages under each required field.
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_d_login_empty_form_stays_on_login`
- **Evidence:** [Screenshot](screenshots/BUG-005.png).

---

## BUG-006 - Cart line price displays $0.00 instead of unit price × quantity

- **Feature:** Cart / Checkout
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open https://with-bugs.practicesoftwaretesting.com/#/
  2. Open product "Combination Pliers" (`$14.15`).
  3. Set quantity to `2`, click "Add to cart", then navigate to cart (`#/checkout`).
- **Expected:** Line price displays `$28.30` (`$14.15 × 2`) and cart total equals `$28.30`.
- **Actual:** Line price displays `$0.00` while the cart total displays the expected `$28.30`.
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_b_cart_has_a_total`
- **Evidence:** [Screenshot](screenshots/BUG-006.png).

---

## BUG-007 - No next-page control for the product catalogue

- **Feature:** Catalogue / Pagination
- **Environment:** BUGGY (reproduced on the Docker CI job).
- **Steps to reproduce:**
  1. Open the home page and wait for the first page of products.
  2. Request `GET /products?page=1` and compare `total` with `per_page`.
  3. Check the first page for a control to reach the next page.
- **Expected:** When `total > per_page`, the catalogue offers a next-page button.
- **Actual:** The API indicates more pages, but the next button is missing on the home page.
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_f_home_lists_products`
- **Evidence:** [Screenshot](screenshots/BUG-007.png) and trace in the `report-buggy` artifact of the run above.

---

## Phân loại các khác biệt không tính lỗi (Environment / Data differences)

- **Đường dẫn (Route):** PROD dùng `/auth/login`, BUGGY dùng `/#/auth/login` (xử lý qua biến `ROUTE_PREFIX=/#`).
- **Dữ liệu đăng ký người dùng:** PROD yêu cầu nested `address` object, BUGGY dùng flat fields `address`, `city`, `country`, `postcode` (xử lý trong fixture `register_user`).
- **Số lượng sản phẩm:** PROD có 50 sản phẩm, BUGGY có 26 sản phẩm (xử lý bằng assertion động, không so sánh số tuyệt đối).
- **API giỏ hàng:** BUGGY không có `/carts` nên fixture bỏ qua đúng ca API giỏ hàng khi `CART_API_AVAILABLE=false`. Các test giỏ hàng trên UI vẫn chạy.
- **Storage lưu token:** Fixture khôi phục `localStorage` trên PROD và `sessionStorage` trên BUGGY. Các ca tài khoản vẫn kiểm tra tên người dùng sau khi trang mở.
