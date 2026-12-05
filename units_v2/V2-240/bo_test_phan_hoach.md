# V2-240 · `ProfilePictureField.has_changed` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 352–355)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_240_ProfilePictureField_has_changed.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``data``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `data` | P1: không phải `dict` (`None`, `str`, `list`) → `False`; P2: `dict` có `action == "keep"` → `False`; P3: `dict` không có khóa `"action"` (mặc định `"keep"`) → `False`; P4: `dict` có `action != "keep"` (vd. `"upload"`, `"delete"`) → `True` | không có | không có biên số – chỉ phân hoạch kiểu và giá trị khóa `"action"` |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-240-BB-01 | `data`: P1 (`None`) | `field = ProfilePictureField()` | `field.has_changed("old.png", None)` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-240-BB-02 | `data`: P1 (`str`) | `field = ProfilePictureField()` | `field.has_changed("old.png", "upload")` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-240-BB-03 | `data`: P2 (`action="keep"`) | `field = ProfilePictureField()` | `field.has_changed("old.png", {"action": "keep"})` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-240-BB-04 | `data`: P3 (thiếu khóa `"action"`) | `field = ProfilePictureField()` | `field.has_changed("old.png", {})` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-240-BB-05 | `data`: P4 (`action="upload"`) | `field = ProfilePictureField()` | `field.has_changed("old.png", {"action": "upload"})` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-240-BB-06 | `data`: P4 (`action="delete"`) | `field = ProfilePictureField()` | `field.has_changed("old.png", {"action": "delete"})` | `True` | Đúng như kết quả mong đợi | Pass |
