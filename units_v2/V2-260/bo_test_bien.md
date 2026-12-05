# V2-260 · `MultiChoiceFilter.get_widget` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 255–266)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_260_MultiChoiceFilter_get_widget.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.choices``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.with_counts``, ``self.label``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.choices`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `len(self.choices)`: 0 (biên dưới), 1 (cận biên dưới); `choice.count`: 0, 1 | Xét biên mạnh (OFAT) |
| ``self.with_counts`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``self.label`` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-260-BB-05 | Biên | `len(self.choices) = 0` (`with_counts=True`) | `self._colors() -> None` | `with_counts=True, label="Tags", choices=[]` | Trả về `SelectMultipleWithCount`, `widget.choices == []` | Đúng như kết quả mong đợi | Pass |
| V2-260-BB-06 | Cận biên | `len(self.choices) = 1`, `choice.count = 0` (biên dưới count) | `self._colors() -> None` | `with_counts=True, label="Tags", choices=[FilterChoice("a", "Alpha", count=0)]` | `len(widget.choices) == 1`, `widget.choices[0][1].count == 0` | Đúng như kết quả mong đợi | Pass |
| V2-260-BB-07 | Cận biên | `len(self.choices) = 1`, `choice.count = 1` (cận biên dưới count) | `self._colors() -> None` | `with_counts=True, label="Tags", choices=[FilterChoice("a", "Alpha", count=1)]` | `len(widget.choices) == 1`, `widget.choices[0][1].count == 1` | Đúng như kết quả mong đợi | Pass |
