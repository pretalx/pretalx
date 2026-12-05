# V2-090 · `shred_speaker_profile` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/domain/profile.py` (dòng 124–146)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_090_shred_speaker_profile.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-090-BB-05 | Biên | `len(profile.answers) == 0` (vòng lặp 0 lần) | `is_managed=True`, `submissions.exists()=False`, `answers=[]` | `shred_speaker_profile(profile)` | Vòng lặp không chạy lần nào, xóa profile và ghi log thành công | Đúng như kết quả mong đợi | Pass |
| V2-090-BB-06 | Cận biên | `len(profile.answers) == 1` (0 + 1, vòng lặp 1 lần) | `is_managed=True`, `submissions.exists()=False`, `answers=[ans1]` | `shred_speaker_profile(profile)` | Gọi `ans1.delete()` đúng 1 lần, xóa profile và ghi log thành công | Đúng như kết quả mong đợi | Pass |
| V2-090-BB-07 | Cận biên | `len(profile.answers) == 2` (1 + 1, vòng lặp 2 lần) | `is_managed=True`, `submissions.exists()=False`, `answers=[ans1, ans2]` | `shred_speaker_profile(profile)` | Gọi `delete()` đúng 1 lần trên mỗi phần tử `ans1`, `ans2`, xóa profile và ghi log thành công | Đúng như kết quả mong đợi | Pass |
