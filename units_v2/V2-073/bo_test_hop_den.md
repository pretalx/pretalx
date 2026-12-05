# Bộ kiểm thử Hộp đen hợp nhất — V2-073 (`get_image_for_model`)

- **File nguồn:** `src/pretalx/common/image.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_073_get_image_for_model.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `model`, `pk`, `field`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `model` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: 'Submission' (gọi select_related('event')); P2: 'Answer' (gọi select_related 4 quan hệ); P3: 'Event' hoặc 'Profilepicture' (không gọi select_related) | P4: tên model không hợp lệ (vd 'Unknown', 'ProfilePicture') → trả về None | không có biên số – chỉ phân hoạch |
| `pk` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: tìm thấy bản ghi (queryset.first() != None) | P2: không tìm thấy bản ghi (queryset.first() == None) → trả về None | không có biên số – chỉ phân hoạch |
| `field` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: thuộc tính tồn tại và truthy → trả về giá trị; P2: thuộc tính không tồn tại hoặc falsy ('', None) → trả về None | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-073-BB-01` | Phân hoạch | model: P4 (không hợp lệ) | - | model='Unknown', pk=1, field='image' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-073-BB-02` | Phân hoạch | model: P1 ('Submission'); pk: P1; field: P1 | Submission(pk=1, image='sub.png') tồn tại | model='Submission', pk=1, field='image' | Gọi select_related('event'), trả về 'sub.png' | Đúng như kết quả mong đợi | **Pass** |
| `V2-073-BB-03` | Phân hoạch | model: P2 ('Answer'); pk: P1; field: P1 | Answer(pk=2, answer_file='ans.png') tồn tại | model='Answer', pk=2, field='answer_file' | Gọi select_related('question__event', 'submission', 'speaker', 'review'), trả về 'ans.png' | Đúng như kết quả mong đợi | **Pass** |
| `V2-073-BB-04` | Phân hoạch | model: P3 ('Event'); pk: P1; field: P1 | Event(pk=3, header_image='hdr.png') tồn tại | model='Event', pk=3, field='header_image' | Không gọi select_related, trả về 'hdr.png' | Đúng như kết quả mong đợi | **Pass** |
| `V2-073-BB-05` | Phân hoạch | model: P3 ('Profilepicture'); pk: P2 (không tìm thấy) | ProfilePicture query trả về None | model='Profilepicture', pk=999, field='image' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-073-BB-06` | Phân hoạch | model: P3 ('Event'); pk: P1; field: P2 (falsy / không tồn tại) | Event(pk=3, header_image='') tồn tại | model='Event', pk=3, field='header_image' và field='missing' | Trả về None cho cả hai trường hợp | Đúng như kết quả mong đợi | **Pass** |
