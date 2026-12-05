# V2-147 · `GroupedSelectMultiple.optgroups` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 360–391)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_147_GroupedSelectMultiple_optgroups.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.choices``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``value` & `self.allow_multiple_selected``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.choices`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử `len(choices)` = 0 (biên dưới), 1, 2 | Xét biên mạnh (OFAT) |
| ``value` & `self.allow_multiple_selected`` | bool | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-147-BB-06 | Biên | `len(choices) = 0` (min, vòng lặp 0 lần) | `self.choices = []` | `optgroups("f", [])` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-147-BB-07 | Cận biên | `len(choices) = 1` (min+1, vòng lặp 1 lần) | 1 lựa chọn thuộc nhóm `"G1"` | `optgroups("f", ["1"])` | Trả về 1 nhóm `("G1", [opt0], 0)` với `subindex=0`, `selected=True` | Đúng như kết quả mong đợi | Pass |
| V2-147-BB-08 | Cận biên | `len(choices) = 2` (min+2, 2 lựa chọn cùng nhóm vs khác nhóm) | 2 lựa chọn khác nhóm `"G1"` và `"G2"` | `optgroups("f", [])` | Trả về 2 nhóm với `group_index` là `0` và `1` | Đúng như kết quả mong đợi | Pass |
