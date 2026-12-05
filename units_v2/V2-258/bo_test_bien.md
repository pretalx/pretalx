# V2-258 · `ActionsColumn.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 270–278)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_258_ActionsColumn___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``actions``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``kwargs` (`exclude_from_export`)`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``actions`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lượng khóa trong `actions`: 0 (biên dưới), 1 (cận biên dưới), 2 | Xét biên mạnh (OFAT) |
| ``kwargs` (`exclude_from_export`)` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-258-BB-05 | Biên | `len(actions) = 0` (biên dưới vòng lặp) | `ActionsColumn` mặc định | `ActionsColumn(actions={})` | `col.actions == {}` và `col.orderable is False` | Đúng như kết quả mong đợi | Pass |
| V2-258-BB-06 | Cận biên | `len(actions) = 1` (cận biên dưới, 1 khóa) | `ActionsColumn` mặc định | `ActionsColumn(actions={"send": {"url": "urls.mail"}})` | `len(col.actions) == 1`, `col.actions["send"]["url"] == "urls.mail"`, giữ nguyên `icon="envelope"` từ `default_actions` | Đúng như kết quả mong đợi | Pass |
| V2-258-BB-07 | Cận biên | `len(actions) = 2` (vòng lặp 2 phần tử) | `ActionsColumn` mặc định | `ActionsColumn(actions={"copy": {"color": "primary"}, "custom": {"icon": "star"}})` | `len(col.actions) == 2`, có cả khóa `"copy"` đã gộp và khóa `"custom"` mới | Đúng như kết quả mong đợi | Pass |
