# V2-393 · `Submission.display_title_with_speakers` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 587–595)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_393_Submission_display_title_with_speakers.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.sorted_speakers` | P1: rỗng (`[]`, không có diễn giả); P2: không rỗng (có >= 1 diễn giả) | | không có biên số – chỉ phân hoạch |
| `self.title` | P1: tiêu đề không rỗng (vd. `"Intro to Python"`); P2: tiêu đề rỗng `""` | | không có biên số – chỉ phân hoạch |
| `self.display_speaker_names` | P1: tên diễn giả (vd. `"Alice, Bob"`) | | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-393-BB-01 | `sorted_speakers`: P1; `title`: P1 | `phrases.base` mặc định | `title="Intro to Python"`, `sorted_speakers=[]`, `display_speaker_names=""` | Tiêu đề bọc ngoặc kép mở/đóng, không có hậu tố `"by ..."` | Đúng như kết quả mong đợi | Pass |
| V2-393-BB-02 | `sorted_speakers`: P2; `title`: P1; `display_speaker_names`: P1 | `phrases.base` mặc định, ngôn ngữ `"en"` | `title="Intro to Python"`, `sorted_speakers=[speaker1]`, `display_speaker_names="Alice, Bob"` | `"{quotation_open}Intro to Python{quotation_close} by Alice, Bob"` | Đúng như kết quả mong đợi | Pass |
| V2-393-BB-03 | `sorted_speakers`: P1; `title`: P2 | `phrases.base` mặc định | `title=""`, `sorted_speakers=[]`, `display_speaker_names=""` | `"{quotation_open}{quotation_close}"` | Đúng như kết quả mong đợi | Pass |
