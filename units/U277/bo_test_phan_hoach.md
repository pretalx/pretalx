# U277 · `OrgaTableMixin.get_queryset` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 662–670)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U277_OrgaTableMixin_get_queryset.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| table_class.base_queryset | P1: table_class=None/không có thuộc tính; P2: kế thừa nguyên PretalxTable.base_queryset; P3: override | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U277-BB-01 | table_class.base_queryset: P1 | table_class=None; model=Submission | get_queryset() | Trả super().get_queryset() | Đúng như kết quả mong đợi | Pass |
| U277-BB-02 | table_class.base_queryset: P2 | table_class=PretalxTable con không override base_queryset | get_queryset() | Trả super().get_queryset(); base_queryset không được gọi | Đúng như kết quả mong đợi | Pass |
| U277-BB-03 | table_class.base_queryset: P3 | table_class override classmethod base_queryset(event, user) | request.event=democon, request.user=orga; get_queryset() | Gọi table_class.base_queryset(democon, orga) và trả kết quả đó | Đúng như kết quả mong đợi | Pass |
