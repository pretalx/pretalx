# U378 · `SpeakerDetail.mails` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/speaker.py` (dòng 162–170)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U378_SpeakerDetail_mails.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| can_view_history (perm person.update_speakerprofile trên event) | V1: True; V2: False | - | không có biên số – chỉ phân hoạch |
| state QueuedMail | M1: SENT | M2: DRAFT/khác (loại) | không có biên số – chỉ phân hoạch |
| to_speakers chứa speaker | T1: có; T2: không (mail cho speaker khác) | - | không có biên số – chỉ phân hoạch |
| số mail SENT tới speaker | N ≥ 0 | - | 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U378-BB-01 | can_view_history: V1; state: M1; to_speakers: T1 | event E, speaker S; user orga; mail m1 SENT tới S; mail m4 SENT tới S và speaker khác | truy cập view.mails | Kết quả gồm m1 và m4, mỗi mail đúng 1 lần (distinct), sắp theo -sent | Đúng như kết quả mong đợi | Pass |
| U378-BB-02 | can_view_history: V1; state: M1; to_speakers: T2 | event E, speaker S; user orga; mail m3 SENT chỉ tới speaker khác | view.mails | QuerySet rỗng (m3 không có trong kết quả) | Đúng như kết quả mong đợi | Pass |
| U378-BB-03 | can_view_history: V2 | event E, speaker S; user reviewer không có quyền update speakerprofile; S có 1 mail SENT | truy cập view.mails | QuerySet rỗng (queued_mails.none()), count()=0 | Đúng như kết quả mong đợi | Pass |
| U378-BB-04 | state: M2 | event E, speaker S; user orga; mail m2 DRAFT gửi S | view.mails | QuerySet rỗng (m2 bị loại vì state khác SENT) | Đúng như kết quả mong đợi | Pass |
