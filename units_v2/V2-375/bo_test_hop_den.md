# Kiểm thử Hộp đen hợp nhất — V2-375 (`Room.clean`)

- **File nguồn:** `src/pretalx/schedule/models/room.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_375_Room_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.hidden | P1: False → hợp lệ; P2: True (chỉ hợp lệ khi pk=None hoặc is_in_use=False) | P3: hidden=True kết hợp pk truthy và is_in_use=True → ValidationError |
| Self.pk | P1: None (phòng mới); P2: giá trị khóa chính truthy (VD: 1) | — |
| Self.is_in_use | P1: False (chưa dùng trong lịch); P2: True (đang dùng trong lịch) | — (kiểu bool) |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-375-BB-01` | Phân hoạch | hidden: P3 (True); pk: P2 (1); is_in_use: P2 (True) | super().clean được stub | hidden=True, pk=1, is_in_use=True | Ném ValidationError chứa lỗi trường "hidden" bằng ROOM_IN_USE_ERROR | Đúng như kết quả mong đợi | **Pass** |
| `V2-375-BB-02` | Phân hoạch | hidden: P1 (False); pk: P2 (1); is_in_use: P2 (True) | super().clean được stub | hidden=False, pk=1, is_in_use=True | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-375-BB-03` | Phân hoạch | hidden: P2 (True); pk: P1 (None); is_in_use: P2 (True) | super().clean được stub | hidden=True, pk=None, is_in_use=True | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-375-BB-04` | Phân hoạch | hidden: P2 (True); pk: P2 (1); is_in_use: P1 (False) | super().clean được stub | hidden=True, pk=1, is_in_use=False | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
