# U146 · `reorder_speakers` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/submission.py` (dòng 526–550)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U146_reorder_speakers.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U146-BB-07 | Biên | role_ids: 0 phần tử (P3) | r1(A),r2(B) | role_ids=[] | Không đổi position; new_order='' khác old_order -> vẫn tạo log với new_data speakers='' [NGHI LỖI: danh sách rỗng ghi log reorder với thứ tự rỗng] | Đúng như kết quả mong đợi | Pass |
| U146-BB-08 | Biên | role_ids: n=1 phần tử (P1) | chỉ r1(A) | role_ids=[str(r1.pk)] | position r1=0; không log (thứ tự giống) | Đúng như kết quả mong đợi | Pass |
| U146-BB-09 | Cận biên | role_ids: n-1 phần tử (P2) | r1(A,0),r2(B,1),r3(C,2) | role_ids=[str(r3.pk), str(r1.pk)] | r3.position=0, r1.position=1, r2 giữ position=1 (trùng) ; log new_data chỉ có C,A [NGHI LỖI: role bị bỏ sót giữ vị trí cũ, có thể trùng position] | Đúng như kết quả mong đợi | Pass |
