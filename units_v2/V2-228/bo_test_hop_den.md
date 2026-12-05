# Bộ kiểm thử Hộp đen hợp nhất — V2-228 (`EventStartpage.can_submit`)

- **File nguồn:** `src/pretalx/cfp/views/event.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_228_EventStartpage_can_submit.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.request.event.cfp.is_open_without_access_code`, `self.access_code`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.request.event.cfp.is_open_without_access_code` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True → trả về True; P2: False → kiểm tra self.access_code | — | không có biên số (bool) – chỉ phân hoạch |
| `self.access_code` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng có is_valid=True; P2: đối tượng có is_valid=False; P3: None | — | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-228-BB-01` | Phân hoạch | is_open_without_access_code: P1 (True); access_code: P3 (None) | cfp.is_open_without_access_code = True, access_code = None | view.can_submit() | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-228-BB-02` | Phân hoạch | is_open_without_access_code: P2 (False); access_code: P1 (is_valid=True) | cfp.is_open_without_access_code = False, access_code.is_valid = True | view.can_submit() | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-228-BB-03` | Phân hoạch | is_open_without_access_code: P2 (False); access_code: P2 (is_valid=False) | cfp.is_open_without_access_code = False, access_code.is_valid = False | view.can_submit() | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-228-BB-04` | Phân hoạch | is_open_without_access_code: P2 (False); access_code: P3 (None) | cfp.is_open_without_access_code = False, access_code = None | view.can_submit() | False | Đúng như kết quả mong đợi | **Pass** |
