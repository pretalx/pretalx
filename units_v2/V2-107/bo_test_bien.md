# V2-107 · `copy_table_exports` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/receivers.py` (dòng 111–148)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_107_copy_table_exports.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `Danh sách `TableExport` của `source``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``other` (slug sự kiện nguồn)`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `Danh sách `TableExport` của `source`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số `TableExport`: 0 (biên), 1, 2 (cận biên) | Xét biên mạnh (OFAT) |
| ``other` (slug sự kiện nguồn)` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-107-BVA-01 | Biên | `len(exports) = 0` | `source` tồn tại; `exports = []` | `copy_table_exports(sender=target, other="src", ...)` | Thoát sớm; `save()` gọi 0 lần | Đúng như kết quả mong đợi | Pass |
| V2-107-BVA-02 | Cận biên | `len(exports) = 1` | `source` tồn tại; `exports = [exp1]` | `copy_table_exports(sender=target, other="src", ...)` | Vòng lặp 1 lần; `exp1.pk is None`, `exp1.event is target`, `exp1.save()` gọi 1 lần | Đúng như kết quả mong đợi | Pass |
| V2-107-BVA-03 | Cận biên | `len(exports) = 2` | `source` tồn tại; `exports = [exp1, exp2]` | `copy_table_exports(sender=target, other="src", ...)` | Vòng lặp 2 lần; cả `exp1` và `exp2` đều có `pk=None`, `event=target` và được `save()` | Đúng như kết quả mong đợi | Pass |
