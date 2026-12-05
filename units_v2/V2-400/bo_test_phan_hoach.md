# V2-400 · `validate_non_independent_category_remains` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/validators/review.py` (dòng 18–26)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_400_validate_non_independent_category_remains.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `category`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| category | P1: `category.event.score_categories` còn ít nhất 1 danh mục khác (`pk != category.pk`) có `is_independent=False` (`exists() == True`) → hợp lệ | P2: `category.event.score_categories` không còn danh mục khác nào có `is_independent=False` (`exists() == False`) → ValidationError | không có biên số/độ dài/ngày-giờ – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-400-BB-01 | category: P1 | Sự kiện có 2 danh mục: `(pk=1, is_independent=False)` và `(pk=2, is_independent=False)` | validate_non_independent_category_remains(category=cat_1) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | Pass |
| V2-400-BB-02 | category: P2 | Sự kiện chỉ có duy nhất danh mục `(pk=1, is_independent=False)` | validate_non_independent_category_remains(category=cat_1) | ValidationError `"You need to keep at least one non-independent score category!"` | Đúng như kết quả mong đợi | Pass |
| V2-400-BB-03 | category: P2 | Sự kiện có `(pk=1, is_independent=False)` và danh mục khác `(pk=2, is_independent=True)` | validate_non_independent_category_remains(category=cat_1) | ValidationError `"You need to keep at least one non-independent score category!"` | Đúng như kết quả mong đợi | Pass |
