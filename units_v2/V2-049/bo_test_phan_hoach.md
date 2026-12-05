# V2-049 · `AvailabilitiesField.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 643–667)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_049_AvailabilitiesField_clean.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``value``, ``self.required``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``value``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `value` | P1: `list` hợp lệ (tự bọc thành `{"availabilities": value}` rồi `json.dumps`); P2: `dict` hợp lệ (chuyển qua `json.dumps`); P3: `str` JSON hợp lệ; P4: rỗng (`""`/`None`) khi `required=False` → `[]` | P5: danh sách rỗng khi `required=True` → `ValidationError(code="required_availability")`; P6: dữ liệu không hợp lệ làm `_validate_availability` ném `ValidationError` | độ dài `list` availability (0, 1, 2); độ dài chuỗi rỗng `""` (0) |
| `self.required` | P1: `False`; P2: `True` | — | không có biên (`bool`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-049-BB-01 | value: P1; required: P2 | `event.id=5`, `_parse` và `_validate` hợp lệ | `value=[{"start": "s1", "end": "e1"}]` | Trả về `[Availability(event_id=5, start="s1", end="e1")]` | Đúng như kết quả mong đợi | Pass |
| V2-049-BB-02 | value: P2; required: P1 | `event.id=5` | `value={"availabilities": [{"start": "s1", "end": "e1"}]}` | Trả về `[Availability(event_id=5, start="s1", end="e1")]` | Đúng như kết quả mong đợi | Pass |
| V2-049-BB-03 | value: P3; required: P1 | `event.id=5` | `value='{"availabilities": [{"start": "s1", "end": "e1"}]}'` | Trả về `[Availability(event_id=5, start="s1", end="e1")]` | Đúng như kết quả mong đợi | Pass |
| V2-049-BB-04 | value: P4; required: P1 | `required=False` | `value=""` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-049-BB-05 | value: P5; required: P2 | `required=True` | `value=[]` | Ném `ValidationError` với `code="required_availability"` | Đúng như kết quả mong đợi | Pass |
| V2-049-BB-06 | value: P6; required: P1 | `_validate_availability` ném `ValidationError("bad")` | `value=[{"bad": 1}]` | Ném `ValidationError("bad")` | Đúng như kết quả mong đợi | Pass |
