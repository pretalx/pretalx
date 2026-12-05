# Bộ kiểm thử Hộp đen hợp nhất — V2-250 (`get_language_from_user`)

- **File nguồn:** `src/pretalx/common/middleware/locale.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_250_get_language_from_user.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.user.is_authenticated`, `request.user.locale (khi is_authenticated=True)`, `supported`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.user.is_authenticated` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: True → gọi validate_language(request.user.locale, supported); P2: False → trả về None | không có | không có biên số – kiểu bool |
| `request.user.locale (khi is_authenticated=True)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: mã ngôn ngữ thuộc supported → trả về mã ngôn ngữ; P2: mã ngôn ngữ không thuộc supported hoặc không hợp lệ → trả về None | không có | không có biên số – chỉ phân hoạch |
| `supported` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: tập không rỗng; P2: tập rỗng [] → trả về None | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-250-BB-01` | Phân hoạch | is_authenticated: P1; locale: P1; supported: P1 | request.user = SimpleNamespace(is_authenticated=True, locale="en") | get_language_from_user(request, ["en", "de"]) | "en" | Đúng như kết quả mong đợi | **Pass** |
| `V2-250-BB-02` | Phân hoạch | is_authenticated: P1; locale: P2; supported: P1 | request.user = SimpleNamespace(is_authenticated=True, locale="fr") | get_language_from_user(request, ["en", "de"]) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-250-BB-03` | Phân hoạch | is_authenticated: P1; supported: P2 | request.user = SimpleNamespace(is_authenticated=True, locale="en") | get_language_from_user(request, []) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-250-BB-04` | Phân hoạch | is_authenticated: P2 | request.user = SimpleNamespace(is_authenticated=False, locale="en") | get_language_from_user(request, ["en", "de"]) | None | Đúng như kết quả mong đợi | **Pass** |
