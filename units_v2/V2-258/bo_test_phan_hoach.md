# V2-258 · `ActionsColumn.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 270–278)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_258_ActionsColumn___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``actions``, ``kwargs` (`exclude_from_export`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``actions``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `actions` | P1: dict rỗng `{}` → `self.actions = {}`; P2: dict có khóa thuộc `default_actions` → gộp bản sao mặc định với `value`; P3: dict có khóa mới không thuộc `default_actions` → lưu trực tiếp `value` | P4: `None` (giá trị mặc định trong signature nhưng gây `AttributeError` khi gọi `actions.items()`) | số lượng khóa trong `actions`: 0 (biên dưới), 1 (cận biên dưới), 2 |
| `kwargs` (`exclude_from_export`) | P1: không truyền `exclude_from_export` → mặc định `True`; P2: truyền `exclude_from_export=False` → giữ nguyên `False` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-258-BB-01 | `actions`: P1; `kwargs`: P1 | `ActionsColumn` mặc định | `ActionsColumn(actions={})` | `col.orderable is False`, `col.exclude_from_export is True`, `col.actions == {}` | Đúng như kết quả mong đợi | Pass |
| V2-258-BB-02 | `actions`: P2; `kwargs`: P1 | `default_actions` có khóa `"copy"` | `ActionsColumn(actions={"copy": {"url": "urls.custom", "icon": "link"}})` | `col.actions["copy"]` kế thừa thuộc tính của `default_actions["copy"]` và ghi đè `url`, `icon`; `default_actions["copy"]` gốc không bị sửa | Đúng như kết quả mong đợi | Pass |
| V2-258-BB-03 | `actions`: P3; `kwargs`: P2 | `default_actions` không có khóa `"archive"` | `ActionsColumn(actions={"archive": {"icon": "archive", "url": "urls.archive"}}, exclude_from_export=False)` | `col.exclude_from_export is False`, `col.orderable is False`, `col.actions == {"archive": {"icon": "archive", "url": "urls.archive"}}` | Đúng như kết quả mong đợi | Pass |
| V2-258-BB-04 | `actions`: P4 (`None` mặc định) | Không truyền `actions` | `ActionsColumn()` | Mong đợi khởi tạo `col.actions == {}`; thực tế ném `AttributeError` [NGHI LỖI: tham số mặc định `actions=None` nhưng không kiểm tra `None` trước khi gọi `actions.items()`] | XFAIL (NGHI LỖI: `actions=None` gây `AttributeError`) | XFAIL |
