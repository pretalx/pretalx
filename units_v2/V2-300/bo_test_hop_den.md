# Bộ kiểm thử Hộp đen hợp nhất — V2-300 (`Recipient.get_display_name`)

- **File nguồn:** `src/pretalx/mail/domain/recipient.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_300_Recipient_get_display_name.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `event` — Kiểu/bước: `domain / object (phân hoạch)`, `nom`: `giá trị hợp lệ mặc định (xem Precondition)`, Biên & cận biên: không có.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self._speaker`, `allow_empty`, `self.user.get_speaker(event, create=False)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self._speaker` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng speaker khác None → ưu tiên dùng _speaker; P2: None → tra cứu theo event hoặc fallback self.user | không có | không có biên số – chỉ phân hoạch |
| `event` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: None (mặc định) → không tra cứu speaker theo event; P2: đối tượng Event khác None → gọi self.user.get_speaker(event | create=False) khi _speaker is None | không có |
| `allow_empty` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: False (mặc định); P2: True (truyền nguyên vẹn vào get_display_name) | không có | không có biên (bool) |
| `self.user.get_speaker(event, create=False)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: trả về speaker khác None; P2: trả về None → fallback self.user | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-300-BB-01` | Phân hoạch | self._speaker: P1; event: P1; allow_empty: P1 | self._speaker có tên "Speaker A", self.user có tên "User A" | get_display_name(event=None, allow_empty=False) | Trả về "Speaker A", không gọi self.user.get_speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-300-BB-02` | Phân hoạch | self._speaker: P1; event: P2; allow_empty: P2 | self._speaker có sẵn, event khác None | get_display_name(event=event, allow_empty=True) | Trả về tên từ self._speaker.get_display_name(allow_empty=True), không gọi self.user.get_speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-300-BB-03` | Phân hoạch | self._speaker: P2; event: P2; get_speaker: P1; allow_empty: P1 | self._speaker=None, user.get_speaker(event, create=False) trả về speaker "Event Speaker" | get_display_name(event=event, allow_empty=False) | Gọi get_speaker(event, create=False) và trả về "Event Speaker" | Đúng như kết quả mong đợi | **Pass** |
| `V2-300-BB-04` | Phân hoạch | self._speaker: P2; event: P2; get_speaker: P2; allow_empty: P2 | self._speaker=None, user.get_speaker(event, create=False) trả về None, user trả về "" khi allow_empty=True | get_display_name(event=event, allow_empty=True) | Gọi get_speaker(event, create=False), fallback sang self.user.get_display_name(allow_empty=True) và trả về "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-300-BB-05` | Phân hoạch | self._speaker: P2; event: P1; allow_empty: P1 | self._speaker=None, self.user có tên "User Only" | get_display_name(event=None, allow_empty=False) | Không gọi get_speaker, trả về "User Only" | Đúng như kết quả mong đợi | **Pass** |
