# U378 · `SpeakerDetail.mails` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/speaker.py` (dòng 162–170)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U378_SpeakerDetail_mails.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U378-BB-05 | Biên | số mail SENT: N=0 (min) | event E, speaker S; user orga; S không có mail | view.mails | count()=0 | Đúng như kết quả mong đợi | Pass |
| U378-BB-06 | Cận biên | số mail SENT: N=1 (min+1) | event E, speaker S; user orga; mail m1 SENT và m2 DRAFT đều gửi S | view.mails | Chỉ [m1] (m2 DRAFT bị loại) | Đúng như kết quả mong đợi | Pass |
| U378-BB-07 | Cận biên | số mail SENT: N=2 (min+2) | event E, speaker S; m1 sent 2026-12-01, m2 sent 2026-12-02 | view.mails | Thứ tự [m2, m1] (order_by -sent) | Đúng như kết quả mong đợi | Pass |
