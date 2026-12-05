# Bộ kiểm thử Hộp đen hợp nhất — V2-388 (`ReviewScoreCategory.clean`)

- **File nguồn:** `src/pretalx/submission/models/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_388_ReviewScoreCategory_clean.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `is_independent`, `_state.adding`, `category non-independent khác trong event`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `is_independent` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| `_state.adding` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (mới); P2: False (đã lưu) | - | không có biên số – chỉ phân hoạch |
| `category non-independent khác trong event` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: còn >=1 | P2: không còn | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U308-BB-01` | Phân hoạch | is_independent: P1; _state.adding: P2 | category đã lưu, không còn category nào khác | is_independent=False; clean() | Không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `U308-BB-02` | Phân hoạch | is_independent: P2; _state.adding: P1 | category mới, event không category khác | is_independent=True; clean() | Không lỗi (bỏ qua kiểm tra khi tạo mới) | Đúng như kết quả mong đợi | **Pass** |
| `U308-BB-03` | Phân hoạch | is_independent: P2; _state.adding: P2; category non-independent khác: P1 | C1 đã lưu, C2 non-independent | C1.is_independent=True; clean() | Không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `U308-BB-04` | Phân hoạch | category non-independent khác: P2 | C1 đã lưu là category non-independent duy nhất | C1.is_independent=True; clean() | ValidationError 'You need to keep at least one non-independent score category!' | Đúng như kết quả mong đợi | **Pass** |
