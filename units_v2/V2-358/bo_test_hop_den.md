# Bộ kiểm thử Hộp đen hợp nhất — V2-358 (`create_speaker_profile`)

- **File nguồn:** `src/pretalx/person/domain/profile.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_358_create_speaker_profile.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `email`, `name`, `tổ hợp email/name`, `locale`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `email` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: chuỗi email; P2: None/'' | - | không có biên số – chỉ phân hoạch |
| `name` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: chuỗi; P2: None/'' | - | không có biên số – chỉ phân hoạch |
| `tổ hợp email/name` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: ít nhất một có giá trị | P2: cả hai rỗng → ValueError | không có biên số – chỉ phân hoạch |
| `locale` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: 'de'; P2: None/'' → lưu None | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U191-BB-01` | Phân hoạch | email: P1; name: P1; tổ hợp email/name: P1; locale: P1 | event E | create_speaker_profile(E, name='Ann', email='a@x.org', locale='de', log_user=orga) | Tạo SpeakerProfile(event=E, name='Ann', email='a@x.org', locale='de', origin=ORGA, user=None); log 'pretalx.speaker.create' orga=True data {'email':'a@x.org','name':'Ann'}; trả về profile | Đúng như kết quả mong đợi | **Pass** |
| `U191-BB-02` | Phân hoạch | email: P1; name: P2; tổ hợp email/name: P1; locale: P2 | event E | create_speaker_profile(E, email='b@x.org', name='', locale='') | profile.name None, email 'b@x.org', locale None; được tạo thành công | Đúng như kết quả mong đợi | **Pass** |
| `U191-BB-03` | Phân hoạch | email: P2; name: P1; tổ hợp email/name: P1; locale: P1 | event E | create_speaker_profile(E, name='Bob', email='', locale='de') | profile.email None, name 'Bob', locale 'de' | Đúng như kết quả mong đợi | **Pass** |
| `U191-BB-04` | Phân hoạch | tổ hợp email/name: P2 | - | create_speaker_profile(E, name='', email=None) | ValueError 'create_speaker_profile() requires an email or a name'; không tạo bản ghi | Đúng như kết quả mong đợi | **Pass** |
