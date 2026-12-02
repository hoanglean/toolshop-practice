# Toolshop Practice - bài thực hành 4 buổi (Automation Testing)

Repo này là "phòng lab" trên lớp. Mỗi buổi có một thư mục bài tập trong `tests/`. Bài nào chưa làm sẽ đỏ (`NotImplementedError`), làm xong thì xanh. Mục tiêu mỗi buổi: biến đỏ thành xanh, đúng luật.

Hệ thống kiểm thử: Toolshop https://practicesoftwaretesting.com (PROD) và https://with-bugs.practicesoftwaretesting.com (BUGGY).

## 1. Cài đặt (làm ở nhà trước buổi 1, khoảng 15 phút)

Cần Python 3.12, Git và một tài khoản GitHub.

**Tạo repo của em từ repo lớp:** mở https://github.com/jameboykks/toolshop-practice, bấm **Use this template**, chọn **Create a new repository**, đặt tên `toolshop-practice`, chọn **Public**. Repo của em có sẵn toàn bộ bài tập và là nơi em đẩy code, chạy CI ở buổi 3. Sau đó clone repo của em về máy:

Windows (PowerShell):

```powershell
git clone https://github.com/<tài-khoản-của-em>/toolshop-practice.git
cd toolshop-practice
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
copy .env.example .env
python tools/doctor.py
```

macOS / Linux:

```bash
git clone https://github.com/<tài-khoản-của-em>/toolshop-practice.git
cd toolshop-practice
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
cp .env.example .env
python tools/doctor.py
```

`tools/doctor.py` kiểm Python, thư viện, trình duyệt, tệp `.env`, kết nối tới Toolshop và GitHub, Git và Node.js. Thấy dòng "Máy đã sẵn sàng" là xong. Dòng nào ghi `[LỖI]` thì làm theo gợi ý ngay bên dưới rồi chạy lại.

Chạy thử bộ test mẫu: `pytest tests/buoi1/test_b1_spaghetti.py` phải ra `4 passed`.

Cần cài thêm trước buổi 4: Node.js bản LTS (https://nodejs.org/), dùng cho Playwright MCP.

Nên làm trước buổi 2: tạo token GitHub (github.com, Settings, Developer settings, Fine-grained tokens, Generate, không cần chọn quyền nào) rồi điền vào dòng `GITHUB_TOKEN=` trong `.env`. Không có token, cả lớp dùng chung mạng trường chỉ được gọi GitHub API 60 lần mỗi giờ.

URL của hệ thống nằm trong tệp `.env` (BASE_URL, API_URL, ROUTE_PREFIX), không bao giờ nằm trong code. Biến đặt trong terminal sẽ được ưu tiên hơn `.env`. Tệp `.env` không được commit.

## 2. Lệnh hay dùng

```bash
pytest tests/buoi1                         # chạy cả buổi 1
pytest tests/buoi1 -k b1_3                 # chỉ bài B1.3
pytest tests/buoi1 -k b1_3 --headed --slowmo 300   # xem trình duyệt chạy chậm
pytest -m smoke                            # chỉ test gắn nhãn smoke
pytest -n auto                             # chạy song song
pytest --tracing on -k b1_4                # ghi trace
playwright show-trace test-results/<tên-test>/trace.zip
playwright codegen https://practicesoftwaretesting.com   # tìm locator
```

## 3. Cấu trúc

```
pages/          page object (BasePage có sẵn, các trang khác có TODO)
tests/buoi1/    Page Object Model
tests/buoi2/    API Toolshop, API GitHub, route / mock, API + UI
tests/buoi3/    BDD (pytest-bdd) - features/ + step definitions
tests/buoi4/    assertion lỏng cần siết để bắt lỗi trên BUGGY
clinic/         "phòng khám flaky" - 5 test bệnh cần chẩn đoán
data/           dữ liệu JSON cho test data-driven
bai-doc/        bài đọc ôn tập mỗi buổi (đọc sau buổi học)
docs/           mẫu BUG_REPORT.md
.github/        workflows/ci.yml.todo có chỗ trống (buổi 3, điền xong đổi tên thành ci.yml), mẫu Pull Request
tools/doctor.py kiểm tra máy trước buổi học
toolshop/       Toolshop chạy bằng Docker cho CI (buổi 3): không cần sửa, xem bai-doc buổi 3 mục 4.3
conftest.py     fixture dùng chung: api, github, test_user, auth_token, auth_headers, logged_in_page
```

## 4. Luật chơi (giống đồ án cuối kỳ)

1. Locator chỉ nằm trong `pages/`. Assertion chỉ nằm trong `tests/`.
2. Không `time.sleep()`, không `wait_for_timeout()`. Chờ bằng `expect()` hoặc `expect_response()`.
3. Không assert số lượng tuyệt đối hay id cụ thể: PROD có 50 sản phẩm, BUGGY có 26.
4. Mỗi test có docstring 3 ý: mục tiêu, tiền điều kiện, kết quả mong đợi.
5. Không dùng tài khoản dùng chung (`customer@`, `customer2@`, `admin@`) trong test. Test cần đăng nhập dùng tài khoản riêng do fixture `test_user` tạo. Test đăng nhập sai dùng email không tồn tại: Toolshop đếm số lần đăng nhập sai và có thể khoá tài khoản, nếu thử sai trên tài khoản dùng chung là khoá luôn cho cả lớp.

## 5. Chạy trên BUGGY (buổi 4)

BUGGY dùng hash routing (`/#/auth/login`), nên cần thêm `ROUTE_PREFIX`:

```bash
# macOS / Linux
BASE_URL=https://with-bugs.practicesoftwaretesting.com API_URL=https://api-with-bugs.practicesoftwaretesting.com ROUTE_PREFIX=/# pytest tests/buoi4
```

```powershell
# Windows PowerShell
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"; $env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"; $env:ROUTE_PREFIX="/#"; pytest tests/buoi4
```

Mở terminal mới (hoặc xoá 3 biến) để quay lại PROD.

Mỗi job CI tự dựng Toolshop bằng Docker (thư mục `toolshop/`) để tránh Cloudflare của site công khai. Job BUGGY dùng `SPRINT: sprint5-with-bugs`, `ROUTE_PREFIX: /#` và `CART_API_AVAILABLE: 'false'`.

## 6. Nhận bài giải sau mỗi buổi

Sau mỗi buổi, thầy đưa bài giải vào repo lớp. Repo của em tạo từ template nên không tự cập nhật; lấy đúng các tệp cần bằng git (chỉ những tệp được nêu bị thay, bản em tự làm vẫn còn trong lịch sử commit):

```bash
git remote add lop https://github.com/jameboykks/toolshop-practice.git   # làm một lần
git fetch lop
git checkout lop/main -- pages tests/buoi1/test_b1_pom.py               # ví dụ: sau buổi 1
git commit -m "Take the session 1 reference solution"
```

| Sau buổi | Đường dẫn cần lấy |
|---|---|
| 1 | `pages tests/buoi1/test_b1_pom.py` |
| 2 | `tests/buoi2` |
| 3 | `tests/buoi3 .github/workflows/ci.yml` |
| 4 | `clinic/test_clinic_fixed.py` |

Muốn so bài của em với bài giải trước khi lấy: `git diff HEAD lop/main -- pages`.

## 7. Bài đọc

Thư mục `bai-doc/` có một bài đọc cho mỗi buổi (25 - 35 phút), cuối bài có câu hỏi tự kiểm tra. Đọc sau buổi học để ôn và trước khi làm phần đồ án tương ứng.

## 8. Bị kẹt?

- Đọc dòng `E ` trong output trước: nó nói locator nào, chờ gì, nhận được gì.
- Chạy `--headed --slowmo 500` để xem.
- Mở trace.
- Sau mỗi buổi giảng viên phát bản `pages/` hoàn chỉnh để ai chậm vẫn theo kịp buổi sau.


![CI](https://github.com/hoanglean/toolshop-practice/actions/workflows/ci.yml/badge.svg)


## 9. Buổi 3 - BDD và GitHub Actions

Chạy các kịch bản BDD:

```powershell
python -m pytest tests/buoi3 -v
```

Kết quả ngày 22/11/2026 là **6 passed**. Bốn kịch bản tìm kiếm gồm ba dòng Examples
và một Scenario không tìm thấy sản phẩm. Hai dòng Examples của giỏ hàng là
Combination Pliers / 1 và Claw Hammer / 3.

Step dùng lại Page Object. Giá trị trả về qua `target_fixture` giữ trang sản phẩm,
đơn giá và giỏ hàng cho các bước tiếp theo. Tham số `{quantity:d}` nhận số nguyên
để tính đơn giá nhân số lượng.

### B3.1 - Đọc lỗi ban đầu

Trước khi bổ sung step, bộ tìm kiếm có 4 test đỏ vì thiếu hai câu
`the search caption mentions "{keyword}"` và `I see the message "{message}"`.
Dòng 11 của search.feature là câu kiểm tra tiêu đề tìm kiếm. Ba dòng Examples
và một Scenario tạo ra bốn test.

### B3.5 - Giải thích cấu hình CI

| Cấu hình | Lý do |
|---|---|
| Push vào main, pull_request, workflow_dispatch | Chạy sau merge, kiểm tra PR và cho phép chạy thủ công khi cần |
| fail-fast: false | Giữ cả ba job để so sánh kết quả và bằng chứng khi một trình duyệt lỗi |
| Chromium, Firefox, WebKit | Chạy toàn bộ suite PROD trên ba engine |
| -n 2 | Giới hạn số worker phù hợp với runner và Toolshop trong job |
| --reruns 1 | Chạy lại tối đa một lần khi có lỗi tạm thời |
| if: always() | Vẫn tải báo cáo và trace lên khi test thất bại |
| report-chromium, report-firefox, report-webkit | Mỗi job tạo artifact riêng |
| Toolshop trong Docker | Dữ liệu được tạo mới cho từng job và tránh Cloudflare của site công khai |

CI chạy cùng bộ test trên PROD và BUGGY. Với BUGGY, fixture dùng hash URL,
khôi phục phiên đăng nhập từ `sessionStorage` và bỏ qua ca API `/carts` vì bản đó
không cung cấp endpoint. Job BUGGY giữ báo cáo thất bại với `continue-on-error: true`.
Lượt CI buổi 3 bên dưới là bằng chứng lịch sử của bộ smoke.

### B3.6-B3.8 - Bằng chứng CI và Trace Viewer

[Lượt CI xanh trên ba trình duyệt](https://github.com/hoanglean/toolshop-practice/actions/runs/44979742754)
có đủ ba artifact báo cáo.

![Ba job CI thành công](docs/evidence/buoi-3-ci-green.png)

[Lượt CI cố ý sai](https://github.com/hoanglean/toolshop-practice/actions/runs/44979947896)
đổi riêng kỳ vọng tiêu đề thành `plierz`. Mỗi job có 1 failed, 3 passed và 1 rerun.
Trang vẫn hiện `Searched for: pliers`, nên assertion sai bị phát hiện.

Bài thử nghiệm dùng `tests/ui/test_smoke.py` vì bộ smoke của repo nhóm nằm ở đây.
Ảnh dưới lấy từ trace Chromium tải trong artifact `report-chromium`.
Bản sửa khôi phục kỳ vọng về `pliers`.

![Trace Chromium hiển thị kỳ vọng plierz và nội dung pliers](docs/evidence/buoi-3-trace-viewer.png)

Trong lượt đỏ, GitHub trả `mergeable_state=blocked`. Nhánh main yêu cầu PR,
ít nhất 1 approval và đủ ba status check `test (chromium)`, `test (firefox)`,
`test (webkit)`, áp dụng cả quản trị viên. PR cần đồng bộ với main trước khi merge.

Để mở lại trace, tải artifact của lượt đỏ, giải nén ngoài repo và chạy
`playwright show-trace <đường-dẫn-trace.zip>`. Artifact được giữ 7 ngày.
Report HTML, trace ZIP, ảnh lỗi tự động, môi trường ảo và .env được loại khỏi commit.
Hai ảnh minh chứng trong docs/evidence được lưu để xem lại trong README.

## 10. Sử dụng AI (Buổi 4 - B4.6 / Sprint 3)

| Test | Công cụ | AI viết gì | Sai ở đâu | Em sửa thành | Commit |
|---|---|---|---|---|---|
| `test_contact_without_subject_shows_error` | Chatbot / AI Agent | Viết test kiểm tra form contact thiếu subject: dùng `expect(contact.subject_error).to_be_visible()` | Assertion lỏng: chỉ kiểm tra hiển thị (`to_be_visible()`), không xác minh nội dung thông báo | Sửa thành `expect(contact.subject_error).to_have_text("Subject is required")` để siết chặt kỳ vọng | `6c4ff00` (draft), `91c7138` (fix) |

AI cũng hỗ trợ rà soát CI, cập nhật fixture cho BUGGY, đối chiếu báo cáo lỗi với log, và viết 4 UI test mục 3.2 trong `tests/ui/test_regression.py` (thanh trượt giá, lọc danh mục `Pliers`, đính kèm tệp 0 byte ở form Contact, mở tab mới link GitHub footer) kèm helper trong `pages/base_page.py` và `pages/home_page.py` (đã tự chạy kiểm chứng thực tế trên cả PROD và BUGGY).

## 11. Báo cáo lỗi BUGGY (Sprint 3)

Danh sách các lỗi thật phát hiện trên môi trường BUGGY được tổng hợp chi tiết tại: [docs/BUG_REPORT.md](docs/BUG_REPORT.md)

## 12. Bảng Test Case tổng hợp

| ID | Chức năng | Mô tả | Các bước chính | Dữ liệu | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-01 | Tìm kiếm | Tìm sản phẩm hợp lệ | Mở trang chủ, nhập từ khóa, bấm Search | `pliers`, `hammer` | Hiển thị danh sách sản phẩm khớp từ khóa |
| TC-02 | Tìm kiếm | Tìm kiếm không có kết quả | Nhập từ khóa không tồn tại, bấm Search | `zzz-no-such-tool` | Số lượng 0, hiện `"There are no products found."` |
| TC-03 | Giỏ hàng | Thêm sản phẩm & kiểm tra thành tiền | Mở sản phẩm, chọn số lượng, Add to cart, mở giỏ | `Combination Pliers`, qty `2` | Toast `"Product added to shopping cart."`, `line_price = unit_price × 2` |
| TC-04 | Đăng nhập | Kiểm tra validation khi bỏ trống form | Mở trang Login, bấm Login khi chưa nhập | Trống | Ở lại `/auth/login`, hiện `"Email is required"` & `"Password is required"` |
| TC-05 | Điều hướng | Kiểm tra nhãn menu Header | Mở trang chủ, kiểm tra menu & nút tìm kiếm | - | Menu hiện `"Contact"`, nút hiện `"Search"` |
| TC-06 | Phân trang | Kiểm tra nút chuyển trang | Mở trang chủ, đối chiếu API `total > per_page` | `page=1` | Hiển thị nút `pagination-next` |
| TC-07 | API Tìm kiếm | Kiểm tra kết quả API `/products/search` | Gọi `GET /products/search?q=wrench` | `q=wrench` | Mọi sản phẩm trả về đều chứa `"wrench"` |
| TC-08 | Liên hệ | Kiểm tra validation thiếu Subject | Mở `/contact`, điền thông tin trừ Subject, gửi | Email hợp lệ, message > 50 ký tự | Hiện lỗi `"Subject is required"` |
| TC-09 | Bộ lọc giá | Lọc sản phẩm bằng thanh trượt giá tối đa | Mở trang chủ, giảm thanh trượt giá max 4 bước (`PageDown`) về 20 | Max price = `20` | `aria-valuenow="20"`, mọi sản phẩm hiển thị có giá `≤ $20` |
| TC-10 | Bộ lọc danh mục | Lọc sản phẩm theo checkbox danh mục | Mở trang chủ, tích chọn checkbox `Pliers` | Category `Pliers` | Checkbox được chọn, chỉ hiển thị sản phẩm thuộc nhóm `Pliers`, không có `Claw Hammer` |
| TC-11 | Liên hệ / Upload | Gửi form Contact kèm tệp rỗng 0 byte | Mở `/contact`, điền đủ thông tin, đính kèm tệp `.txt` 0 byte, bấm Send | `empty-note.txt` (0 byte), subject `customer-service` | Gửi thành công, hiện thông báo `"Thanks for your message!"` |
| TC-12 | Điều hướng / Tab mới | Mở liên kết GitHub ở chân trang sang tab mới | Mở trang chủ, bấm liên kết GitHub ở footer | - | Mở tab mới tới `github.com/testsmith-io/practice-software-testing` |

## 13. Phân công công việc

| Thành viên | Nhiệm vụ |
|---|---|
| `hoanglean` | Page Object, UI và smoke test buổi 1, API và mocking buổi 2, BDD và CI ba trình duyệt buổi 3 |
| `Datnguyenbin197` | Sửa clinic, siết assertion, job BUGGY, báo cáo lỗi và bài test Contact có AI hỗ trợ trong PR #4 |

## 14. B4.2 - Đọc trace sắp xếp giá

Chạy `pytest tests/buoi1 -k b1_7 --tracing on` trên public PROD. Hai ca đều pass.
Kết quả dưới đây lấy từ trace Chromium của ca `price-asc`.

1. Khi chọn sắp xếp, trình duyệt gọi `QUERY /products` tới API Toolshop.
   Body JSON là `{"page":"0","sort":"price,asc","between":"price,1,100","is_rental":"false"}`.
2. Trong lượt này, bước dài nhất là chờ phản hồi danh sách sản phẩm khi mở trang chủ (khoảng 2,34 giây).
   Sau khi chọn sort, bước đợi dấu mốc sắp xếp mất khoảng 0,91 giây.
3. Khi đọc giá, `sorting_completed` đã hiển thị. Lệnh đợi dấu mốc hoàn tất trước khi test đọc các ô giá.


