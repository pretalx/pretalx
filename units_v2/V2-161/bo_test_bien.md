# V2-161 · `PretalxTable.configuration_form` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/table.py` (dòng 374–383)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_161_PretalxTable_configuration_form.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.available_columns``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.configurable``, ``self.default_columns``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.available_columns`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `len(available_columns)`: 0 (biên `> 0` sai), 1 (cận biên `0+1`, `> 0` đúng) | Xét biên mạnh (OFAT) |
| ``self.configurable`` | bool | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``self.default_columns`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-161-BB-06 | Biên | `len(available_columns) = 0` (ngưỡng `> 0` sai) | `configurable=True`, `default_columns=[]`, `available_columns=[]` | `PretalxTable.configuration_form.func(self)` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-161-BB-07 | Cận biên | `len(available_columns) = 1` (`0 + 1`, ngưỡng `> 0` đúng) | `configurable=True`, `default_columns=[]`, `available_columns=['col1']` | `PretalxTable.configuration_form.func(self)` | Trả về `TablePreferencesForm(table=self)` | Đúng như kết quả mong đợi | Pass |
