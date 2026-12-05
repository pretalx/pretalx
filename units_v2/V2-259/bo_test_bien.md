# V2-259 · `JSONSerializer.render` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/export.py` (dòng 184–202)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_259_JSONSerializer_render.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``table` (`export_column_names()`, `as_values()`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``file``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``table` (`export_column_names()`, `as_values()`)` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số dòng dữ liệu sau tiêu đề: 0 (biên dưới), 1 (cận biên dưới), 2 | Xét biên mạnh (OFAT) |
| ``file`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-259-BB-06 | Biên | số dòng dữ liệu = 0 (biên dưới vòng lặp) | `serializer = JSONSerializer()` | `names=["k"]`, `rows=iter([["K"]])`, `file=BytesIO()` | Nội dung ghi chính xác là `"[]"` | Đúng như kết quả mong đợi | Pass |
| V2-259-BB-07 | Cận biên | số dòng dữ liệu = 1 (cận biên dưới) | `serializer = JSONSerializer()` | `names=["k"]`, `rows=iter([["K"], ["v1"]])`, `file=BytesIO()` | JSON parse ra `[{"k": "v1"}]`, không chứa `"},\n"` | Đúng như kết quả mong đợi | Pass |
| V2-259-BB-08 | Cận biên | số dòng dữ liệu = 2 (chuyển trạng thái `empty=False`) | `serializer = JSONSerializer()` | `names=["k"]`, `rows=iter([["K"], ["v1"], ["v2"]])`, `file=BytesIO()` | JSON parse ra `[{"k": "v1"}, {"k": "v2"}]`, chứa `"},\n"` | Đúng như kết quả mong đợi | Pass |
