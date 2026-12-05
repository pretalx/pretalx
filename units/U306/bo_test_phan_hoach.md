# U306 · `SubmitterAccessCodeForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/access_code.py` (dòng 17–30)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U306_SubmitterAccessCodeForm___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| kwargs['instance'] | P1: None (tạo mới); P2: có instance | - | không có biên số – chỉ phân hoạch |
| kwargs['initial'] | P1: không truyền; P2: dict có sẵn | - | không có biên số – chỉ phân hoạch |
| event.has_active_tracks | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U306-BB-01 | instance: P1; initial: P2; has_active_tracks: P1 | event có ST1, track active T1; event khác có T9; mock generate_code='ABC123' | SubmitterAccessCodeForm(event=ev, initial={'maximum_uses':3}) | form.initial = {'maximum_uses':3, 'code':'ABC123'}; submission_types queryset chỉ type của ev; 'tracks' có, queryset={T1} | Đúng như kết quả mong đợi | Pass |
| U306-BB-02 | instance: P2; initial: P1; has_active_tracks: P2 | access code có sẵn code='XYZ'; event không track active | SubmitterAccessCodeForm(event=ev, instance=ac) | Không sinh code mới (code hiển thị 'XYZ'); 'tracks' không có trong form.fields | Đúng như kết quả mong đợi | Pass |
