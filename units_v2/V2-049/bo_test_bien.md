# V2-049 · `AvailabilitiesField.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 643–667)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_049_AvailabilitiesField_clean.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``value``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.required``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``value`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `list` availability (0, 1, 2); độ dài chuỗi rỗng `""` (0) | Xét biên mạnh (OFAT) |
| ``self.required`` | bool | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-049-BB-07 | Biên | `value` là `list` độ dài 0 (`[]`), `required=False` | `required=False` | `value=[]` | Trả về `[]` (vòng lặp 0 lần) | Đúng như kết quả mong đợi | Pass |
| V2-049-BB-08 | Biên | `value` là `list` độ dài 0 (`[]`), `required=True` | `required=True` | `value=[]` | Ném `ValidationError` (`code="required_availability"`) | Đúng như kết quả mong đợi | Pass |
| V2-049-BB-09 | Cận biên | `value` là `list` độ dài 1 | `required=True` | `value=[{"start": "s1", "end": "e1"}]` | Trả về 1 `Availability` | Đúng như kết quả mong đợi | Pass |
| V2-049-BB-10 | Cận biên | `value` là `list` độ dài 2 | `required=True` | `value=[{"start": "s1", "end": "e1"}, {"start": "s2", "end": "e2"}]` | Trả về 2 `Availability` | Đúng như kết quả mong đợi | Pass |
| V2-049-BB-11 | Biên | `value` là chuỗi rỗng `""` (độ dài 0), `required=False` | `required=False` | `value=""` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
