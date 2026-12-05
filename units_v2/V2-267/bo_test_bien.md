# V2-267 · `resolve_choices` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/templatetags/history.py` (dòng 27–30)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_267_resolve_choices.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``value``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``choices``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``value`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `len(value)` khi là `list`/`tuple`: 0 (biên dưới), 1 (cận biên dưới), 2 (có dấu `", "`) | Xét biên mạnh (OFAT) |
| ``choices`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-267-BB-06 | Biên | `len(value) = 0` (`list` rỗng) | `choices={"a": "A"}` | `resolve_choices(choices, [])` | `""` | Đúng như kết quả mong đợi | Pass |
| V2-267-BB-07 | Cận biên | `len(value) = 1` (1 phần tử, không có dấu phẩy) | `choices={"a": "A"}` | `resolve_choices(choices, ["a"])` | `"A"` | Đúng như kết quả mong đợi | Pass |
| V2-267-BB-08 | Cận biên | `len(value) = 2` (2 phần tử, có dấu `", "`) | `choices={"a": "A", "b": "B"}` | `resolve_choices(choices, ["a", "b"])` | `"A, B"` | Đúng như kết quả mong đợi | Pass |
