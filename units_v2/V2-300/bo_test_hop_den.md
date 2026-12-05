# Kiểm thử Hộp đen hợp nhất — V2-300 (`Recipient.get_display_name`)

- **File nguồn:** `src/pretalx/mail/domain/recipient.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_300_Recipient_get_display_name.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Event | Trạng thái / đối tượng (không có biên số) | mức bình thường (xem điều kiện nền) | không có |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Self._speaker, Allow_empty, Self.user.get_speaker(event, create=False).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self._speaker | P1: đối tượng speaker khác None → ưu tiên dùng _speaker; P2: None → tra cứu theo event hoặc fallback self.user | không có |
| Event | P1: None (mặc định) → không tra cứu speaker theo event; P2: đối tượng Event khác None → gọi self.user.get_speaker(event | create=False) khi _speaker is None |
| Allow_empty | P1: False (mặc định); P2: True (truyền nguyên vẹn vào get_display_name) | không có |
| Self.user.get_speaker(event, create=False) | P1: trả về speaker khác None; P2: trả về None → fallback self.user | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-300-BB-01` | Phân hoạch | self._speaker: P1; event: P1; allow_empty: P1 | self._speaker có tên "Speaker A", self.user có tên "User A" | get_display_name(event=None, allow_empty=False) | Trả về "Speaker A", không gọi self.user.get_speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-300-BB-02` | Phân hoạch | self._speaker: P1; event: P2; allow_empty: P2 | self._speaker có sẵn, event khác None | get_display_name(event=event, allow_empty=True) | Trả về tên từ self._speaker.get_display_name(allow_empty=True), không gọi self.user.get_speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-300-BB-03` | Phân hoạch | self._speaker: P2; event: P2; get_speaker: P1; allow_empty: P1 | self._speaker=None, user.get_speaker(event, create=False) trả về speaker "Event Speaker" | get_display_name(event=event, allow_empty=False) | Gọi get_speaker(event, create=False) và trả về "Event Speaker" | Đúng như kết quả mong đợi | **Pass** |
| `V2-300-BB-04` | Phân hoạch | self._speaker: P2; event: P2; get_speaker: P2; allow_empty: P2 | self._speaker=None, user.get_speaker(event, create=False) trả về None, user trả về "" khi allow_empty=True | get_display_name(event=event, allow_empty=True) | Gọi get_speaker(event, create=False), fallback sang self.user.get_display_name(allow_empty=True) và trả về "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-300-BB-05` | Phân hoạch | self._speaker: P2; event: P1; allow_empty: P1 | self._speaker=None, self.user có tên "User Only" | get_display_name(event=None, allow_empty=False) | Không gọi get_speaker, trả về "User Only" | Đúng như kết quả mong đợi | **Pass** |
