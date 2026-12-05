# Kiểm thử Hộp đen hợp nhất — V2-317 (`SubmissionValuesMixin.column_prefetches`)

- **File nguồn:** `src/pretalx/orga/tables/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_317_SubmissionValuesMixin_column_prefetches.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Columns | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | số cột `len(columns)` = 0, 1; số cột thuộc `slot_columns` = 0, 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Self.event.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Columns | P1: không chứa "tags", "resources" và không giao slot_columns; P2: chứa "tags"/"resources", không giao slot_columns; P3: giao slot_columns khác rỗng (không chứa "tags"/"resources"); P4: chứa cả "tags"/"resources" và giao slot_columns | không có phân hoạch lỗi kiểu với đầu vào là set[str] |
| Self.event | P1: event khác None (truthy); P2: event = None (falsy) | không có phân hoạch không hợp lệ |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-317-BB-01` | Phân hoạch | columns: P1; self.event: P1 | self.event = event | column_prefetches({'title', 'state'}) | [], không gọi current_slots_prefetch | Đúng như kết quả mong đợi | **Pass** |
| `V2-317-BB-02` | Phân hoạch | columns: P2; self.event: P1 | self.event = event | column_prefetches({'tags', 'resources'}) | ['tags', 'resources'], không gọi current_slots_prefetch | Đúng như kết quả mong đợi | **Pass** |
| `V2-317-BB-03` | Phân hoạch | columns: P3; self.event: P1 | self.event = event; stub current_slots_prefetch(event) -> slot_pf | column_prefetches({'room'}) | [slot_pf] | Đúng như kết quả mong đợi | **Pass** |
| `V2-317-BB-04` | Phân hoạch | columns: P4; self.event: P1 | self.event = event; stub current_slots_prefetch(event) -> slot_pf | column_prefetches({'tags', 'start_time'}) | ['tags', slot_pf] | Đúng như kết quả mong đợi | **Pass** |
| `V2-317-BB-05` | Phân hoạch | columns: P3; self.event: P2 | self.event = None | column_prefetches({'room', 'end'}) | [], không gọi current_slots_prefetch | Đúng như kết quả mong đợi | **Pass** |
| `V2-317-BB-06` | Biên | len(columns) = 0 (tập rỗng, 0 cột slot) | self.event = event | column_prefetches(set()) | [], không gọi current_slots_prefetch | Đúng như kết quả mong đợi | **Pass** |
| `V2-317-BB-07` | Biên | len(columns & slot_columns) = 1 (1 cột slot tối thiểu) | self.event = event; stub current_slots_prefetch(event) -> slot_pf | column_prefetches({'start'}) | [slot_pf], gọi current_slots_prefetch đúng 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-317-BB-08` | Cận biên | len(columns & slot_columns) = 2 (min+1 cột slot) | self.event = event; stub current_slots_prefetch(event) -> slot_pf | column_prefetches({'start', 'end_date'}) | [slot_pf], vẫn chỉ gọi current_slots_prefetch đúng 1 lần | Đúng như kết quả mong đợi | **Pass** |
