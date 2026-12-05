# V2-031 · `JSONSerializer.format_value` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/export.py` (dòng 169–182)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_031_JSONSerializer_format_value.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``value``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.locale``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``value`` | float / Decimal (2 chữ số thập phân) (`ε = 0.01`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử của `list`/`tuple`/`set`: `0`, `1` | Xét biên mạnh (OFAT) |
| ``self.locale`` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-031-BB-09 | Biên | `len(list) = 0` (`[]`) | `self.locale = None` | `[]` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-031-BB-10 | Cận biên | `len(list) = 1` (`[Decimal("0.01")]`) | `self.locale = None` | `[Decimal("0.01")]` | `["0.01"]` | Đúng như kết quả mong đợi | Pass |
| V2-031-BB-11 | Biên | `len(set) = 0` (`set()`) | `self.locale = None` | `set()` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-031-BB-12 | Cận biên | `len(set) = 1` (`{1}`) | `self.locale = None` | `{1}` | `[1]` | Đúng như kết quả mong đợi | Pass |
