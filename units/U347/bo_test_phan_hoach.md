# U347 · `OrgaTableMixin.get_table_kwargs` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 704–710)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U347_OrgaTableMixin_get_table_kwargs.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.event / request.user | P1: có; P2: thiếu thuộc tính -> None | - | không có biên số – chỉ phân hoạch |
| self.filterset | P1: đối tượng TableFilterSet; P2: None/không có | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U347-BB-01 | request.event / request.user: P1; self.filterset: P1 | request.event=democon, request.user=orga; view.filterset=fs (TableFilterSet) | get_table_kwargs() | Dict chứa các khoá của super và event=democon, user=orga, filterset is fs | Đúng như kết quả mong đợi | Pass |
| U347-BB-02 | request.event / request.user: P2; self.filterset: P2 | request không gán event và user; view không có filterset | get_table_kwargs() | kwargs['event'] is None, kwargs['user'] is None; không có khoá 'filterset' | Đúng như kết quả mong đợi | Pass |
