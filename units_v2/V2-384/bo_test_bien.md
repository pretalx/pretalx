# V2-384 · `ReviewScoreCategoryForm.get_label_fields` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/forms/review.py` (dòng 181–184)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_384_ReviewScoreCategoryForm_get_label_fields.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.label_fields``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `trường `self[f"value_{id}"]`, `self[f"label_{id}"]``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.label_fields`` | float / Decimal (2 chữ số thập phân) (`ε = 0.01`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `self.label_fields`: 0 (biên dưới), 1 (cận biên), 2 (nhiều phần tử) | Xét biên mạnh (OFAT) |
| `trường `self[f"value_{id}"]`, `self[f"label_{id}"]`` | float / Decimal (2 chữ số thập phân) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-384-BB-04 | Biên | `len(self.label_fields) = 0` (biên dưới vòng lặp) | `fields = {}` | `self.label_fields = []` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-384-BB-05 | Cận biên | `len(self.label_fields) = 1` (min + 1) | `fields = {"value_1": "v1", "label_1": "l1"}` | `self.label_fields = [{"score": obj(id=1)}]` | `[("v1", "l1")]` | Đúng như kết quả mong đợi | Pass |
| V2-384-BB-06 | Cận biên | `len(self.label_fields) = 2` (min + 2) | `fields` có đủ cặp cho `id=1` và `id=2` | `self.label_fields` gồm 2 phần tử `id=1`, `id=2` | `[("v1", "l1"), ("v2", "l2")]` | Đúng như kết quả mong đợi | Pass |
