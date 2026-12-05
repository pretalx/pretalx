# V2-393 · `Submission.display_title_with_speakers` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 587–595)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_393_Submission_display_title_with_speakers.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.sorted_speakers``, ``self.title``, ``self.display_speaker_names``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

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
