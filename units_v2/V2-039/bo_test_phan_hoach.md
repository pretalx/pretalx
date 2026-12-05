# U037 · `SpeakerMergeForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 250–316)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U037_SpeakerMergeForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `giá trị các field MERGE_PROFILE_FIELDS`, `locale`, `profile_picture_id`, `availabilities`, `answers cho câu hỏi speaker active`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| giá trị các field MERGE_PROFILE_FIELDS | P1: có giá trị; P2: None → '' | - | không có biên số – chỉ phân hoạch |
| locale | P1: mã có trong named_locales → tên hiển thị; P2: mã không có → giữ nguyên | - | không có biên số – chỉ phân hoạch |
| profile_picture_id | P1: ít nhất một có; P2: cả hai không | - | không có biên số – chỉ phân hoạch |
| availabilities | P1: ít nhất một có; P2: cả hai rỗng | - | không có biên số – chỉ phân hoạch |
| answers cho câu hỏi speaker active | P1: một hoặc hai bên có; P2: không bên nào | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U037-BB-01 | giá trị các field MERGE_PROFILE_FIELDS: P1; locale: P1; profile_picture_id: P1; availabilities: P1; answers cho câu hỏi speaker active: P1 | event named_locales [('en','English'),('de','Deutsch')]; merged.name='M', merged.locale='de', merged có 1 availability, trả lời câu hỏi speaker active q1 'X'; survivor có ảnh, không availability, không trả lời q1 | SpeakerMergeForm(merged=m, survivor=s) | Mục name merged_value='M'; mục locale merged_value=='Deutsch'; biography kind 'markdown', name/email/locale kind 'text'; có mục 'picture' kind 'picture' merged_value None; có mục 'availability' merged_value list 1 phần tử, survivor_value []; có mục 'question_<q1.pk>' label=q1.question, merged_value='X', survivor_value='' | Đúng như kết quả mong đợi | Pass |
| U037-BB-02 | giá trị các field MERGE_PROFILE_FIELDS: P2; locale: P2; profile_picture_id: P2; availabilities: P2; answers cho câu hỏi speaker active: P2 | survivor.name=None; merged.locale='fr' (không thuộc event); cả hai không ảnh, không availability; câu hỏi q2 active không ai trả lời | SpeakerMergeForm(merged=m, survivor=s) | items có đúng 4 mục name/biography/email/locale; mục name survivor_value=''; mục locale merged_value=='fr'; không có mục 'picture', 'availability', 'question_<q2.pk>' | Đúng như kết quả mong đợi | Pass |
