# Bộ kiểm thử Hộp đen hợp nhất — V2-346 (`OrganiserDetail.get_context_data`)

- **File nguồn:** `src/pretalx/orga/views/organiser.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_346_OrganiserDetail_get_context_data.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.user.is_administrator`, `request.organiser`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.user.is_administrator` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| `request.organiser` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có; P2: None/không có thuộc tính | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U291-BB-01` | Phân hoạch | request.user.is_administrator: P1; request.organiser: P1 | user is_administrator=True; request.organiser=org | GET trang organiser | context['submit_buttons_extra']==[delete_link(org.orga_urls.delete)]; context['submit_buttons'] là list 1 Button | Đúng như kết quả mong đợi | **Pass** |
| `U291-BB-02` | Phân hoạch | request.user.is_administrator: P2 | user thường có quyền organiser; request.organiser=org | GET trang organiser | 'submit_buttons_extra' không có; submit_buttons có 1 Button | Đúng như kết quả mong đợi | **Pass** |
| `U291-BB-03` | Phân hoạch | request.organiser: P2 | admin; request không có thuộc tính organiser | get_context_data() | Không AttributeError; không có 'submit_buttons_extra'; submit_buttons có 1 Button | Đúng như kết quả mong đợi | **Pass** |
