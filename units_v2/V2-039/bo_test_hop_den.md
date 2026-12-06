# Kiểm thử Hộp đen hợp nhất — V2-039 (`SpeakerMergeForm.__init__`)

- **File nguồn:** `src/pretalx/person/interfaces/forms/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_039_SpeakerMergeForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Giá trị các field MERGE_PROFILE_FIELDS | P1: có giá trị; P2: None → '' | — |
| Locale | P1: mã có trong named_locales → tên hiển thị; P2: mã không có → giữ nguyên | — |
| Profile_picture_id | P1: ít nhất một có; P2: cả hai không | — |
| Availabilities | P1: ít nhất một có; P2: cả hai rỗng | — |
| Answers cho câu hỏi speaker active | P1: một hoặc hai bên có; P2: không bên nào | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-039-BB-01` | Phân hoạch | giá trị các field MERGE_PROFILE_FIELDS: P1; locale: P1; profile_picture_id: P1; availabilities: P1; answers cho câu hỏi speaker active: P1 | event named_locales [('en','English'),('de','Deutsch')]; merged.name='M', merged.locale='de', merged có 1 availability, trả lời câu hỏi speaker active q1 'X'; survivor có ảnh, không availability, không trả lời q1 | SpeakerMergeForm(merged=m, survivor=s) | Mục name merged_value='M'; mục locale merged_value=='Deutsch'; biography kind 'markdown', name/email/locale kind 'text'; có mục 'picture' kind 'picture' merged_value None; có mục 'availability' merged_value list 1 phần tử, survivor_value []; có mục 'question_<q1.pk>' label=q1.question, merged_value='X', survivor_value='' | Đúng như kết quả mong đợi | **Pass** |
| `V2-039-BB-02` | Phân hoạch | giá trị các field MERGE_PROFILE_FIELDS: P2; locale: P2; profile_picture_id: P2; availabilities: P2; answers cho câu hỏi speaker active: P2 | survivor.name=None; merged.locale='fr' (không thuộc event); cả hai không ảnh, không availability; câu hỏi q2 active không ai trả lời | SpeakerMergeForm(merged=m, survivor=s) | items có đúng 4 mục name/biography/email/locale; mục name survivor_value=''; mục locale merged_value=='fr'; không có mục 'picture', 'availability', 'question_<q2.pk>' | Đúng như kết quả mong đợi | **Pass** |
