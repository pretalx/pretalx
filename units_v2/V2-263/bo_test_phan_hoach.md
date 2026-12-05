# V2-263 · `ObjectTypeFilter.get_choices` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/log.py` (dòng 22–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_263_ObjectTypeFilter_get_choices.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.event``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.event``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.event` | P1: `None` (falsy) → trả `[]`; P2: `event` hợp lệ có 0 `ContentType` trong `ActivityLog` → trả `[]`; P3: `event` hợp lệ có nhiều `ContentType` → danh sách `FilterChoice` sắp xếp tăng dần theo `str(label)` | không có | số lượng `ContentType` trả về: 0 (biên dưới), 1 (cận biên dưới), 2 (cần sắp xếp) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-263-BB-01 | `self.event`: P1 | `self.event = None` | `ObjectTypeFilter.get_choices(fake)` | Trả về `[]` và không truy vấn `ActivityLog` | Đúng như kết quả mong đợi | Pass |
| V2-263-BB-02 | `self.event`: P2 | `self.event = ev`, `ActivityLog`/`ContentType` trả rỗng `[]` | `ObjectTypeFilter.get_choices(fake)` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-263-BB-03 | `self.event`: P3 | `self.event = ev`, `ContentType` gồm id=2 (nhãn `"Track"`) và id=1 (nhãn `"Event"`) | `ObjectTypeFilter.get_choices(fake)` | `[FilterChoice(value="1", label="Event"), FilterChoice(value="2", label="Track")]` (đã sắp xếp tăng dần theo nhãn) | Đúng như kết quả mong đợi | Pass |
