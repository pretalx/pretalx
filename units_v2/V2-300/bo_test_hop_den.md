# Kiểm thử Hộp đen hợp nhất — V2-300 (`Recipient.get_display_name`)

- **File nguồn:** `src/pretalx/mail/domain/recipient.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_300_Recipient_get_display_name.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Hồ sơ diễn giả mặc định (self._speaker) | P1: có sẵn đối tượng diễn giả → ưu tiên dùng trực tiếp; P2: None → tra cứu theo sự kiện hoặc dùng người dùng gốc | không có |
| Sự kiện (event) | P1: None (mặc định) → không tra cứu theo sự kiện; P2: có đối tượng sự kiện → gọi tra cứu khi chưa có hồ sơ diễn giả | không có |
| Cho phép rỗng (allow_empty) | P1: False (mặc định); P2: True (truyền nguyên vẹn vào hàm lấy tên hiển thị) | không có |
| Kết quả tra cứu diễn giả theo sự kiện | P1: tìm thấy đối tượng diễn giả; P2: None → dùng tên hiển thị của người dùng gốc | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-300-BB-01` | Phân hoạch | self._speaker: P1; event: P1; allow_empty: P1 | self._speaker có tên "Speaker A", self.user có tên "User A" | get_display_name(event=None, allow_empty=False) | Trả về "Speaker A", không gọi self.user.get_speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-300-BB-02` | Phân hoạch | self._speaker: P1; event: P2; allow_empty: P2 | self._speaker có sẵn, event khác None | get_display_name(event=event, allow_empty=True) | Trả về tên từ self._speaker.get_display_name(allow_empty=True), không gọi self.user.get_speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-300-BB-03` | Phân hoạch | self._speaker: P2; event: P2; get_speaker: P1; allow_empty: P1 | self._speaker=None, user.get_speaker(event, create=False) trả về speaker "Event Speaker" | get_display_name(event=event, allow_empty=False) | Gọi get_speaker(event, create=False) và trả về "Event Speaker" | Đúng như kết quả mong đợi | **Pass** |
| `V2-300-BB-04` | Phân hoạch | self._speaker: P2; event: P2; get_speaker: P2; allow_empty: P2 | self._speaker=None, user.get_speaker(event, create=False) trả về None, user trả về "" khi allow_empty=True | get_display_name(event=event, allow_empty=True) | Gọi get_speaker(event, create=False), fallback sang self.user.get_display_name(allow_empty=True) và trả về "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-300-BB-05` | Phân hoạch | self._speaker: P2; event: P1; allow_empty: P1 | self._speaker=None, self.user có tên "User Only" | get_display_name(event=None, allow_empty=False) | Không gọi get_speaker, trả về "User Only" | Đúng như kết quả mong đợi | **Pass** |
