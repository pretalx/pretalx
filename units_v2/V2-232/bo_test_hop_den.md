# Bộ kiểm thử Hộp đen hợp nhất — V2-232 (`SubmissionsEditView.get`)

- **File nguồn:** `src/pretalx/cfp/views/user.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_232_SubmissionsEditView_get.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `is_htmx(request) (header HX-Request)`, `get_htmx_target(request) (header HX-Target)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `is_htmx(request) (header HX-Request)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (request HTMX); P2: False (request thường) | không có | không có biên số – kiểu bool |
| `get_htmx_target(request) (header HX-Target)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: bắt đầu bằng 'table-content' (vd. 'table-content', 'table-content-signups'); P2: không bắt đầu bằng 'table-content' (vd. 'other-panel', '') | không có | không có biên số – kiểm tra tiền tố chuỗi |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-232-BB-01` | Phân hoạch | is_htmx: P1; HX-Target: P1 | HX-Request: true; HX-Target: table-content-1; path=/ev/me/submissions/ABC/?sort=state | view.get(request) | Render 'common/includes/table.html#table-content' với {'table': signup_table}, đặt self.object, gắn HX-Push-Url bằng full path | Đúng như kết quả mong đợi | **Pass** |
| `V2-232-BB-02` | Phân hoạch | is_htmx: P1; HX-Target: P2 | HX-Request: true; HX-Target: sidebar | view.get(request) | Ủy quyền và trả về kết quả từ super().get(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-232-BB-03` | Phân hoạch | is_htmx: P2; HX-Target: P1 | Không có HX-Request; HX-Target: table-content | view.get(request) | Ủy quyền và trả về kết quả từ super().get(request) | Đúng như kết quả mong đợi | **Pass** |
