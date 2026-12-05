# U131 · `parse_attributes` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/components.py` (dòng 91–113)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U131_parse_attributes.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `token.split_contents() (số bit thuộc tính)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `dạng của mỗi bit`, `name so với props`, `slots`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `token.split_contents() (số bit thuộc tính)` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | 0, 1, 2 thuộc tính | Xét biên mạnh (OFAT) |
| `dạng của mỗi bit` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `name so với props` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `slots` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U131-BB-07 | Biên | token.split_contents() (số bit thuộc tính): P1 / số thuộc tính: 0; slots: P1 | parser mock compile_filter; props={'label','color'}, slots=() | token '{% button %}' | Trả về {} | Đúng như kết quả mong đợi | Pass |
| U131-BB-08 | Cận biên | token.split_contents() (số bit thuộc tính): P2 / số thuộc tính: 1 | như trên | token "{% button label='Save' %}" | Trả về {'label': parser.compile_filter("'Save'")}; compile_filter gọi 1 lần với "'Save'" | Đúng như kết quả mong đợi | Pass |
| U131-BB-09 | Cận biên | token.split_contents() (số bit thuộc tính): P2 / số thuộc tính: 2 | như trên | token "{% button label='Save' color='danger' %}" | Trả về dict 2 khóa 'label','color' | Đúng như kết quả mong đợi | Pass |
