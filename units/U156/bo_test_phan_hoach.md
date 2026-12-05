# U156 · `TableFilterSet.values` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 507–522)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U156_TableFilterSet_values.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| apply_initials | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| Input [self] → data có tham số filter nào | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| filter.get_initial() | P1: None; P2: scalar; P3: list/set | - | không có biên số – chỉ phân hoạch |
| filter.is_available() | P1: True; P2: False (khi có param) | - | không có biên số – chỉ phân hoạch |
| cache | P1: lần gọi đầu; P2: lần gọi lại | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U156-BB-01 | apply_initials: P1; data có tham số filter nào: P2; filter.get_initial(): P3; filter.is_available(): P1; cache: P1 | filter 'state' MultiChoice có get_initial()=['submitted'] và choice submitted | data=QueryDict() | values={'state':['submitted']}; self.data được thay bằng bản copy có state=submitted | Đúng như kết quả mong đợi | Pass |
| U156-BB-02 | apply_initials: P1; data có tham số filter nào: P1; filter.is_available(): P1; cache: P2 | filter 'state' MultiChoice có get_initial()=['submitted'], choice submitted/accepted | data=QueryDict('state=accepted'); gọi values 2 lần, đổi data giữa 2 lần | values={'state':['accepted']} (không áp initial); filter.value == ['accepted']; lần gọi 2 trả cùng object, không parse lại | Đúng như kết quả mong đợi | Pass |
| U156-BB-03 | apply_initials: P2 | như trên | data=QueryDict() | values={'state':[]} | Đúng như kết quả mong đợi | Pass |
| U156-BB-04 | filter.get_initial(): P2 | BooleanFilter get_initial()=True | data rỗng, apply True | values[...]=True [NGHI LỖI: _apply_initials ghi str(True)='True', BooleanFilter.parse không nhận chuỗi này nên trả None] | XFAIL (NGHI LỖI: _apply_initials ghi str(True)='True', BooleanFilter.parse không nhận -> None) | XFAIL |
| U156-BB-05 | filter.get_initial(): P1 | filter 'state' MultiChoice có get_initial()=None | data=QueryDict(), apply_initials=True | values={'state':[]} (không có initial nào được áp) | Đúng như kết quả mong đợi | Pass |
| U156-BB-06 | filter.is_available(): P2 | ChoiceFilter min_choices=2 nhưng chỉ 1 choice | data=QueryDict('track=1') | values['track']='' (parse dữ liệu rỗng) | Đúng như kết quả mong đợi | Pass |
