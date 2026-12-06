# Kiểm thử Hộp đen hợp nhất — V2-358 (`create_speaker_profile`)

- **File nguồn:** `src/pretalx/person/domain/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_358_create_speaker_profile.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Email | P1: chuỗi email; P2: None/'' | — |
| Name | P1: chuỗi; P2: None/'' | — |
| Tổ hợp email/name | P1: ít nhất một có giá trị | P2: cả hai rỗng → ValueError |
| Locale | P1: 'de'; P2: None/'' → lưu None | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-358-BB-01` | Phân hoạch | email: P1; name: P1; tổ hợp email/name: P1; locale: P1 | event E | create_speaker_profile(E, name='Ann', email='a@x.org', locale='de', log_user=orga) | Tạo SpeakerProfile(event=E, name='Ann', email='a@x.org', locale='de', origin=ORGA, user=None); log 'pretalx.speaker.create' orga=True data {'email':'a@x.org','name':'Ann'}; trả về profile | Đúng như kết quả mong đợi | **Pass** |
| `V2-358-BB-02` | Phân hoạch | email: P1; name: P2; tổ hợp email/name: P1; locale: P2 | event E | create_speaker_profile(E, email='b@x.org', name='', locale='') | profile.name None, email 'b@x.org', locale None; được tạo thành công | Đúng như kết quả mong đợi | **Pass** |
| `V2-358-BB-03` | Phân hoạch | email: P2; name: P1; tổ hợp email/name: P1; locale: P1 | event E | create_speaker_profile(E, name='Bob', email='', locale='de') | profile.email None, name 'Bob', locale 'de' | Đúng như kết quả mong đợi | **Pass** |
| `V2-358-BB-04` | Phân hoạch | tổ hợp email/name: P2 | - | create_speaker_profile(E, name='', email=None) | ValueError 'create_speaker_profile() requires an email or a name'; không tạo bản ghi | Đúng như kết quả mong đợi | **Pass** |
