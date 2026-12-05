# U146 · `reorder_speakers` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/submission.py` (dòng 526–550)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U146_reorder_speakers.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| role_ids (pk dạng str) | P1: hoán vị đầy đủ của roles; P2: tập con; P3: rỗng | P4: chứa pk không tồn tại / pk kiểu int | số phần tử: 0, 1, n-1, n |
| thứ tự mới so với cũ | P1: khác (có log); P2: giống (không log) | - | không có biên số – chỉ phân hoạch |
| person / orga | P1: mặc định orga=True; P2: orga=False | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U146-BB-01 | role_ids: P1; thứ tự: P1; person/orga: P1 | submission có roles r1(A,pos0), r2(B,pos1) | role_ids=[str(r2.pk), str(r1.pk)], person=orga | r2.position=0, r1.position=1; log 'pretalx.submission.speakers.reorder' old_data '- A\n- B', new_data '- B\n- A' | Đúng như kết quả mong đợi | Pass |
| U146-BB-02 | role_ids: P1; thứ tự: P2; person/orga: P2 | r1(A,pos0), r2(B,pos1) | role_ids=[str(r1.pk), str(r2.pk)], orga=False, person=speaker | position r1=0, r2=1 được bulk_update; thứ tự không đổi nên không tạo log | Đúng như kết quả mong đợi | Pass |
| U146-BB-03 | role_ids: P2; thứ tự: P1; person/orga: P1 | r1(A,0), r2(B,1), r3(C,2) | role_ids=[str(r2.pk)], person=orga | r2.position=0; r1 (0), r3 (2) giữ vị trí cũ -> r1 và r2 trùng position 0; log reorder new_data '- B' [NGHI LỖI: role bị bỏ sót giữ vị trí cũ, có thể trùng position] | Đúng như kết quả mong đợi | Pass |
| U146-BB-04 | role_ids: P1 (có pk trùng); thứ tự: P1; person/orga: P1 | r1(A),r2(B) | role_ids=[str(r1.pk), str(r1.pk)] | r1.position=1; new_data '- A\n- A' [NGHI LỖI: không chặn pk trùng] | Đúng như kết quả mong đợi | Pass |
| U146-BB-05 | role_ids: P4 | r1, r2 | role_ids=['99999'] | Raise ValueError("Unknown speaker role: '99999'"); không bulk_update | Đúng như kết quả mong đợi | Pass |
| U146-BB-06 | role_ids: P4 (kiểu int) | r1 | role_ids=[r1.pk] (int) | Raise ValueError('Unknown speaker role: <pk>') do role_map dùng key str | Đúng như kết quả mong đợi | Pass |
