# Kiểm thử Hộp đen hợp nhất — V2-073 (`get_image_for_model`)

- **File nguồn:** `src/pretalx/common/image.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_073_get_image_for_model.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Model | P1: 'Submission' (gọi select_related('event')); P2: 'Answer' (gọi select_related 4 quan hệ); P3: 'Event' hoặc 'Profilepicture' (không gọi select_related) | P4: tên model không hợp lệ (vd 'Unknown', 'ProfilePicture') → trả về None |
| Pk | P1: tìm thấy bản ghi (queryset.first() != None) | P2: không tìm thấy bản ghi (queryset.first() == None) → trả về None |
| Field | P1: thuộc tính tồn tại và truthy → trả về giá trị; P2: thuộc tính không tồn tại hoặc falsy ('', None) → trả về None | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-073-BB-01` | Phân hoạch | model: P4 (không hợp lệ) | - | model='Unknown', pk=1, field='image' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-073-BB-02` | Phân hoạch | model: P1 ('Submission'); pk: P1; field: P1 | Submission(pk=1, image='sub.png') tồn tại | model='Submission', pk=1, field='image' | Gọi select_related('event'), trả về 'sub.png' | Đúng như kết quả mong đợi | **Pass** |
| `V2-073-BB-03` | Phân hoạch | model: P2 ('Answer'); pk: P1; field: P1 | Answer(pk=2, answer_file='ans.png') tồn tại | model='Answer', pk=2, field='answer_file' | Gọi select_related('question__event', 'submission', 'speaker', 'review'), trả về 'ans.png' | Đúng như kết quả mong đợi | **Pass** |
| `V2-073-BB-04` | Phân hoạch | model: P3 ('Event'); pk: P1; field: P1 | Event(pk=3, header_image='hdr.png') tồn tại | model='Event', pk=3, field='header_image' | Không gọi select_related, trả về 'hdr.png' | Đúng như kết quả mong đợi | **Pass** |
| `V2-073-BB-05` | Phân hoạch | model: P3 ('Profilepicture'); pk: P2 (không tìm thấy) | ProfilePicture query trả về None | model='Profilepicture', pk=999, field='image' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-073-BB-06` | Phân hoạch | model: P3 ('Event'); pk: P1; field: P2 (falsy / không tồn tại) | Event(pk=3, header_image='') tồn tại | model='Event', pk=3, field='header_image' và field='missing' | Trả về None cho cả hai trường hợp | Đúng như kết quả mong đợi | **Pass** |
