# Kiểm thử Hộp đen hợp nhất — V2-191 (`TalkSlot.id_suffix`)

- **File nguồn:** `src/pretalx/schedule/models/slot.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_191_TalkSlot_id_suffix.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| All_slots (danh sách TalkSlot cùng (submission_id, schedule_id) sắp theo start) | Ngày giờ (bước nhảy 1 giây) | mốc thời gian giữa khoảng hợp lệ | len(all_slots): 0 (1-1, bất thường), 1 (biên trả về ""), 2 (1+1, trả về "-0" / "-1") |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Self.event.get_feature_flag("present_multiple_times").

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.event.get_feature_flag("present_multiple_times") | P1: False → trả về ""; P2: True → truy vấn all_slots | không có |
| All_slots (danh sách TalkSlot cùng (submission_id, schedule_id) sắp theo start) | P1: len == 1 (chứa self) → ""; P2: len >= 2 (chứa self ở vị trí i) → f"-{i}" | P3: len == 0 hoặc không chứa self → ValueError |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-191-BB-01` | Phân hoạch | present_multiple_times: P1 | event.get_feature_flag("present_multiple_times") == False | TalkSlot.id_suffix.func(slot) | " và không truy vấn TalkSlot.objects.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-191-BB-02` | Phân hoạch | present_multiple_times: P2; all_slots: P1 | Cờ True; all_slots = [slot] | TalkSlot.id_suffix.func(slot) | " | Đúng như kết quả mong đợi | **Pass** |
| `V2-191-BB-03` | Phân hoạch | present_multiple_times: P2; all_slots: P2 (self ở vị trí 0) | Cờ True; all_slots = [slot, other1, other2] | TalkSlot.id_suffix.func(slot) | "-0" | Đúng như kết quả mong đợi | **Pass** |
| `V2-191-BB-04` | Phân hoạch | present_multiple_times: P2; all_slots: P2 (self ở vị trí 2) | Cờ True; all_slots = [other1, other2, slot] | TalkSlot.id_suffix.func(slot) | "-2" | Đúng như kết quả mong đợi | **Pass** |
| `V2-191-BB-05` | Phân hoạch | present_multiple_times: P2; all_slots: P3 | Cờ True; all_slots = [] | TalkSlot.id_suffix.func(slot) | Ném ValueError | Đúng như kết quả mong đợi | **Pass** |
| `V2-191-BB-06` | Cận biên | len(all_slots) == 0 (1 - 1, P3) | Cờ present_multiple_times bật; all_slots = [] | TalkSlot.id_suffix.func(slot) | Ném ValueError | Đúng như kết quả mong đợi | **Pass** |
| `V2-191-BB-07` | Biên | len(all_slots) == 1 (ngưỡng == 1, P1) | Cờ present_multiple_times bật; all_slots = [slot] | TalkSlot.id_suffix.func(slot) | " | Đúng như kết quả mong đợi | **Pass** |
| `V2-191-BB-08` | Cận biên | len(all_slots) == 2 (1 + 1, P2, vị trí đầu) | Cờ present_multiple_times bật; all_slots = [slot, other] | TalkSlot.id_suffix.func(slot) | "-0" | Đúng như kết quả mong đợi | **Pass** |
| `V2-191-BB-09` | Cận biên | len(all_slots) == 2 (1 + 1, P2, vị trí cuối) | Cờ present_multiple_times bật; all_slots = [other, slot] | TalkSlot.id_suffix.func(slot) | "-1" | Đúng như kết quả mong đợi | **Pass** |
