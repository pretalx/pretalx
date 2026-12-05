# V2-073 · `get_image_for_model` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/image.py` (dòng 244–264)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_073_get_image_for_model.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `model`, `pk`, `field`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| model | P1: 'Submission' (gọi select_related('event')); P2: 'Answer' (gọi select_related 4 quan hệ); P3: 'Event' hoặc 'Profilepicture' (không gọi select_related) | P4: tên model không hợp lệ (vd 'Unknown', 'ProfilePicture') → trả về None | không có biên số – chỉ phân hoạch |
| pk | P1: tìm thấy bản ghi (queryset.first() != None) | P2: không tìm thấy bản ghi (queryset.first() == None) → trả về None | không có biên số – chỉ phân hoạch |
| field | P1: thuộc tính tồn tại và truthy → trả về giá trị; P2: thuộc tính không tồn tại hoặc falsy ('', None) → trả về None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-073-BB-01 | model: P4 (không hợp lệ) | - | model='Unknown', pk=1, field='image' | Trả về None | Đúng như kết quả mong đợi | Pass |
| V2-073-BB-02 | model: P1 ('Submission'); pk: P1; field: P1 | Submission(pk=1, image='sub.png') tồn tại | model='Submission', pk=1, field='image' | Gọi select_related('event'), trả về 'sub.png' | Đúng như kết quả mong đợi | Pass |
| V2-073-BB-03 | model: P2 ('Answer'); pk: P1; field: P1 | Answer(pk=2, answer_file='ans.png') tồn tại | model='Answer', pk=2, field='answer_file' | Gọi select_related('question__event', 'submission', 'speaker', 'review'), trả về 'ans.png' | Đúng như kết quả mong đợi | Pass |
| V2-073-BB-04 | model: P3 ('Event'); pk: P1; field: P1 | Event(pk=3, header_image='hdr.png') tồn tại | model='Event', pk=3, field='header_image' | Không gọi select_related, trả về 'hdr.png' | Đúng như kết quả mong đợi | Pass |
| V2-073-BB-05 | model: P3 ('Profilepicture'); pk: P2 (không tìm thấy) | ProfilePicture query trả về None | model='Profilepicture', pk=999, field='image' | Trả về None | Đúng như kết quả mong đợi | Pass |
| V2-073-BB-06 | model: P3 ('Event'); pk: P1; field: P2 (falsy / không tồn tại) | Event(pk=3, header_image='') tồn tại | model='Event', pk=3, field='header_image' và field='missing' | Trả về None cho cả hai trường hợp | Đúng như kết quả mong đợi | Pass |
