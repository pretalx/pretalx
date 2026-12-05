# U088 · `Command.build_cfp_stage` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/management/commands/create_test_event.py` (dòng 168–229)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U088_Command_build_cfp_stage.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U088-BB-05 | Biên | target_talk_submissions (random_int 40..65): min=40; target_workshop_submissions (13..20): min=13; target_speaker_count: min=29; số lần thêm speaker phụ (random_int 5..15): 5 | event có cfp.deadline=now-10 ngày, loại 'Talk','Workshop'; mock fake.random_int lần lượt 40,13,29,5; mock build_speaker/build_submission | build_cfp_stage() | build_speaker gọi 29 lần; build_submission gọi 53 lần (13 workshop, 40 talk); số thời điểm theo khung: 5 trong [-20d,-7d], 2 trong [-7d,-3d], 2 trong [-3d,-1d], 44 trong [-1d,mốc]; speakers.add gọi 5 lần | Đúng như kết quả mong đợi | Pass |
| U088-BB-06 | Biên | target_talk_submissions (random_int 40..65): max=65; target_workshop_submissions (13..20): max=20; target_speaker_count: max=77; số lần thêm speaker phụ (random_int 5..15): 15 | mock random_int 65,20,77,15 | build_cfp_stage() | build_speaker gọi 77 lần; build_submission 85 lần; khung thời gian 8/4/4/69; speakers.add gọi 15 lần | Đúng như kết quả mong đợi | Pass |
| U088-BB-07 | Biên | target_speaker_count: 48 (max với total=53) | mock random_int 40,13,48,5 | build_cfp_stage() | speakers có 53 phần tử (48 + 5 lặp lại); 53 submission | Đúng như kết quả mong đợi | Pass |
| U088-BB-08 | Biên | event.cfp.deadline so với now(): deadline = now | deadline=now=2025-05-01 12:00:00 (freeze) | build_cfp_stage() | Mốc = 12:00:00; mọi thời điểm <= mốc | Đúng như kết quả mong đợi | Pass |
| U088-BB-09 | Cận biên | event.cfp.deadline so với now(): deadline = now-1s (P1) | freeze now=2025-05-01 12:00:00; deadline=2025-05-01 11:59:59 | build_cfp_stage() | Mọi submission_time <= 11:59:59 và >= deadline-20 ngày | Đúng như kết quả mong đợi | Pass |
| U088-BB-10 | Cận biên | event.cfp.deadline so với now(): deadline = now+1s (P2) | freeze now=2025-05-01 12:00:00; deadline=2025-05-01 12:00:01 | build_cfp_stage() | Mốc = now (12:00:00); không thời điểm nào vượt now | Đúng như kết quả mong đợi | Pass |
