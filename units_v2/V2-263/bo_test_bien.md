# V2-263 · `ObjectTypeFilter.get_choices` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/log.py` (dòng 22–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_263_ObjectTypeFilter_get_choices.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.event``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.event`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lượng `ContentType` trả về: 0 (biên dưới), 1 (cận biên dưới), 2 (cần sắp xếp) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-263-BB-04 | Biên | số `ContentType` = 0 (biên dưới) | `self.event = ev`, ORM trả rỗng `[]` | `ObjectTypeFilter.get_choices(fake)` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-263-BB-05 | Cận biên | số `ContentType` = 1 (cận biên dưới) | `self.event = ev`, ORM trả `[ct(id=10, label="Room")]` | `ObjectTypeFilter.get_choices(fake)` | `[FilterChoice(value="10", label="Room")]` | Đúng như kết quả mong đợi | Pass |
| V2-263-BB-06 | Cận biên | số `ContentType` = 2 (ngược thứ tự nhãn) | `self.event = ev`, ORM trả `[ct(id=5, label="Zeta"), ct(id=3, label="Alpha")]` | `ObjectTypeFilter.get_choices(fake)` | `[FilterChoice(value="3", label="Alpha"), FilterChoice(value="5", label="Zeta")]` | Đúng như kết quả mong đợi | Pass |
