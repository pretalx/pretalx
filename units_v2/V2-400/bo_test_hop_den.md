# Bộ kiểm thử Hộp đen hợp nhất — V2-400 (`validate_non_independent_category_remains`)

- **File nguồn:** `src/pretalx/submission/validators/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_400_validate_non_independent_category_remains.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `category`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `category` | float / Decimal (ε = 0.01) | giá trị giữa miền (2 chữ số thập phân) | P1: category.event.score_categories còn ít nhất 1 danh mục khác (pk != category.pk) có is_independent=False (exists() == True) → hợp lệ | P2: category.event.score_categories không còn danh mục khác nào có is_independent=False (exists() == False) → ValidationError | không có biên số/độ dài/ngày-giờ – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-400-BB-01` | Phân hoạch | category: P1 | Sự kiện có 2 danh mục: (pk=1, is_independent=False) và (pk=2, is_independent=False) | validate_non_independent_category_remains(category=cat_1) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-400-BB-02` | Phân hoạch | category: P2 | Sự kiện chỉ có duy nhất danh mục (pk=1, is_independent=False) | validate_non_independent_category_remains(category=cat_1) | ValidationError "You need to keep at least one non-independent score category!" | Đúng như kết quả mong đợi | **Pass** |
| `V2-400-BB-03` | Phân hoạch | category: P2 | Sự kiện có (pk=1, is_independent=False) và danh mục khác (pk=2, is_independent=True) | validate_non_independent_category_remains(category=cat_1) | ValidationError "You need to keep at least one non-independent score category!" | Đúng như kết quả mong đợi | **Pass** |
