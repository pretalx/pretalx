# V2-070 · `PretalxSerializer.get_extra_flex_field` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/api/serializers/mixins.py` (dòng 139–155)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_070_PretalxSerializer_get_extra_flex_field.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `extra_field`, `self.extra_flex_field_config (nested value[1])`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `self._extra_flex_field_serializers`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `extra_field` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | len(expand[0]): 0 và 1 | Xét biên mạnh (OFAT) |
| `self.extra_flex_field_config (nested value[1])` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số khóa trong extra_flex_field_config: 1 và 2 | Xét biên mạnh (OFAT) |
| `self._extra_flex_field_serializers` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-070-BB-05 | Biên | len(expand[0]) == 0 (danh sách expand rỗng) | extra_flex_field_config={'expand': ([], {})} | extra_field='answers' | Trả về None | Đúng như kết quả mong đợi | Pass |
| V2-070-BB-06 | Cận biên | len(expand[0]) == 1 và len(extra_flex_field_config) == 1 (vòng lặp 1 lần) | extra_flex_field_config={'expand': (['answers'], {})} | extra_field='answers' | Khởi tạo và trả về serializer | Đúng như kết quả mong đợi | Pass |
| V2-070-BB-07 | Cận biên | len(extra_flex_field_config) == 2 (vòng lặp 2 lần, có khóa nested) | extra_flex_field_config={'expand': (['answers'], {}), 'fields': ([], {'answers': ['id']})} | extra_field='answers' | Khởi tạo serializer kèm fields=['id'] | Đúng như kết quả mong đợi | Pass |
