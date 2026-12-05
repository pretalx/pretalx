# Bộ kiểm thử Hộp đen hợp nhất — V2-191 (`TalkSlot.id_suffix`)

- **File nguồn:** `src/pretalx/schedule/models/slot.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_191_TalkSlot_id_suffix.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `all_slots (danh sách TalkSlot cùng (submission_id, schedule_id) sắp theo start)` — Kiểu/bước: `datetime (ε = 1 giây)`, `nom`: `mốc thời gian giữa khoảng hợp lệ`, Biên & cận biên: len(all_slots): 0 (1-1, bất thường), 1 (biên trả về ""), 2 (1+1, trả về "-0" / "-1").
  - ``all_slots` (danh sách `TalkSlot` cùng `(submission_id, schedule_id)` sắp theo `start`)` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `len(all_slots)`: `0` (`1-1`, bất thường), `1` (biên trả về `""`), `2` (`1+1`, trả về `"-0"` / `"-1"`).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.event.get_feature_flag("present_multiple_times")`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.event.get_feature_flag("present_multiple_times")` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: False → trả về ""; P2: True → truy vấn all_slots | không có | Không có biên số – chỉ phân hoạch |
| `all_slots (danh sách TalkSlot cùng (submission_id, schedule_id) sắp theo start)` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: len == 1 (chứa self) → ""; P2: len >= 2 (chứa self ở vị trí i) → f"-{i}" | P3: len == 0 hoặc không chứa self → ValueError | len(all_slots): 0 (1-1, bất thường), 1 (biên trả về ""), 2 (1+1, trả về "-0" / "-1") |
| ``all_slots` (danh sách `TalkSlot` cùng `(submission_id, schedule_id)` sắp theo `start`)` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | `len(all_slots)`: `0` (`1-1`, bất thường), `1` (biên trả về `""`), `2` (`1+1`, trả về `"-0"` / `"-1"`) |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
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
