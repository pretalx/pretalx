# Bộ kiểm thử Hộp đen hợp nhất — V2-231 (`SubmissionsEditView.signup_capacity`)

- **File nguồn:** `src/pretalx/cfp/views/user.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_231_SubmissionsEditView_signup_capacity.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.signup_enabled`, `self.object.effective_signup_capacity`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.signup_enabled` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: False → trả về None; P2: True → trả về self.object.effective_signup_capacity | không có | không có biên số – kiểu bool chỉ phân hoạch |
| `self.object.effective_signup_capacity` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: số nguyên dương (vd. 50); P2: None (không giới hạn chỗ) | không có | không có biên – hàm chỉ trả thẳng thuộc tính |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-231-BB-01` | Phân hoạch | self.signup_enabled: P1 | view.signup_enabled = False; view.object.effective_signup_capacity = 50 | view.signup_capacity | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-231-BB-02` | Phân hoạch | self.signup_enabled: P2; effective_signup_capacity: P1 | view.signup_enabled = True; view.object.effective_signup_capacity = 50 | view.signup_capacity | Trả về 50 | Đúng như kết quả mong đợi | **Pass** |
| `V2-231-BB-03` | Phân hoạch | self.signup_enabled: P2; effective_signup_capacity: P2 | view.signup_enabled = True; view.object.effective_signup_capacity = None | view.signup_capacity | Trả về None | Đúng như kết quả mong đợi | **Pass** |
