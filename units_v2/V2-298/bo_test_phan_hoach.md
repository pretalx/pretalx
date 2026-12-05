# V2-298 · `validate_team_has_permission` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/validators/team.py` (dòng 17–19)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_298_validate_team_has_permission.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``data``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``data``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `data` | P1: có ít nhất 1 trường trong `TEAM_PERMISSION_FIELDS` mang giá trị truthy (`True`) → hợp lệ (`None`) | P2: tất cả trường trong `TEAM_PERMISSION_FIELDS` đều `False` → `ValidationError`; P3: `data` rỗng `{}` hoặc chỉ có khóa không thuộc `TEAM_PERMISSION_FIELDS` → `ValidationError` | số lượng quyền được bật trong 6 trường `TEAM_PERMISSION_FIELDS`: 0, 1, 2, 5, 6 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-298-BB-01 | data: P1 | không có | `validate_team_has_permission({"is_reviewer": True, "can_create_events": False})` | Trả về `None` (không lỗi) | Đúng như kết quả mong đợi | Pass |
| V2-298-BB-02 | data: P2 | không có | `validate_team_has_permission({f: False for f in TEAM_PERMISSION_FIELDS})` | Ném `ValidationError` `"Please pick at least one permission for this team!"` | Đúng như kết quả mong đợi | Pass |
| V2-298-BB-03 | data: P3 | không có | `validate_team_has_permission({"name": "Reviewers"})` | Ném `ValidationError` `"Please pick at least one permission for this team!"` | Đúng như kết quả mong đợi | Pass |
