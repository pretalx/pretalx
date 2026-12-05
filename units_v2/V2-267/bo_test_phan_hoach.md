# V2-267 · `resolve_choices` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/templatetags/history.py` (dòng 27–30)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_267_resolve_choices.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``value``, ``choices``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``value``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `choices` | P1: dict có khóa khớp với giá trị đầu vào; P2: dict rỗng hoặc không có khóa khớp → giữ nguyên giá trị gốc | không có | không có biên số – chỉ phân hoạch |
| `value` | P1: `list` hoặc `tuple` gồm các phần tử có/không khớp `choices` → chuỗi nối bởi `", "`; P2: giá trị đơn khớp `choices` → nhãn tương ứng; P3: giá trị đơn không khớp `choices` → chính `value` | không có | `len(value)` khi là `list`/`tuple`: 0 (biên dưới), 1 (cận biên dưới), 2 (có dấu `", "`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-267-BB-01 | `choices`: P1; `value`: P1 (`list`) | `choices={"a": "Alpha", "b": "Beta"}` | `resolve_choices(choices, ["a", "x", "b"])` | `"Alpha, x, Beta"` | Đúng như kết quả mong đợi | Pass |
| V2-267-BB-02 | `choices`: P1; `value`: P1 (`tuple`) | `choices={1: "One", 2: "Two"}` | `resolve_choices(choices, (1, 2))` | `"One, Two"` | Đúng như kết quả mong đợi | Pass |
| V2-267-BB-03 | `choices`: P1; `value`: P2 | `choices={"open": "Open"}` | `resolve_choices(choices, "open")` | `"Open"` | Đúng như kết quả mong đợi | Pass |
| V2-267-BB-04 | `choices`: P2; `value`: P3 | `choices={"open": "Open"}` | `resolve_choices(choices, "closed")` | `"closed"` | Đúng như kết quả mong đợi | Pass |
| V2-267-BB-05 | `choices`: P2; `value`: P3 (`None`) | `choices={}` | `resolve_choices(choices, None)` | `None` | Đúng như kết quả mong đợi | Pass |
