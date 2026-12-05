# Bộ kiểm thử Hộp đen hợp nhất — V2-317 (`SubmissionValuesMixin.column_prefetches`)

- **File nguồn:** `src/pretalx/orga/tables/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_317_SubmissionValuesMixin_column_prefetches.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `columns` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số cột `len(columns)` = 0, 1; số cột thuộc `slot_columns` = 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.event`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `columns` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: không chứa "tags", "resources" và không giao slot_columns; P2: chứa "tags"/"resources", không giao slot_columns; P3: giao slot_columns khác rỗng (không chứa "tags"/"resources"); P4: chứa cả "tags"/"resources" và giao slot_columns | không có phân hoạch lỗi kiểu với đầu vào là set[str] | số cột `len(columns)` = 0, 1; số cột thuộc `slot_columns` = 0, 1, 2 |
| `self.event` | int / miền có thứ tự | Norm (mặc định hợp lệ) | P1: event khác None (truthy); P2: event = None (falsy) | không có phân hoạch không hợp lệ | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-317-BB-01` | Phân hoạch | columns: P1; self.event: P1 | self.event = event | column_prefetches({'title', 'state'}) | [], không gọi current_slots_prefetch | Đúng như kết quả mong đợi | **Pass** |
| `V2-317-BB-02` | Phân hoạch | columns: P2; self.event: P1 | self.event = event | column_prefetches({'tags', 'resources'}) | ['tags', 'resources'], không gọi current_slots_prefetch | Đúng như kết quả mong đợi | **Pass** |
| `V2-317-BB-03` | Phân hoạch | columns: P3; self.event: P1 | self.event = event; stub current_slots_prefetch(event) -> slot_pf | column_prefetches({'room'}) | [slot_pf] | Đúng như kết quả mong đợi | **Pass** |
| `V2-317-BB-04` | Phân hoạch | columns: P4; self.event: P1 | self.event = event; stub current_slots_prefetch(event) -> slot_pf | column_prefetches({'tags', 'start_time'}) | ['tags', slot_pf] | Đúng như kết quả mong đợi | **Pass** |
| `V2-317-BB-05` | Phân hoạch | columns: P3; self.event: P2 | self.event = None | column_prefetches({'room', 'end'}) | [], không gọi current_slots_prefetch | Đúng như kết quả mong đợi | **Pass** |
| `V2-317-BB-06` | Biên | len(columns) = 0 (tập rỗng, 0 cột slot) | self.event = event | column_prefetches(set()) | [], không gọi current_slots_prefetch | Đúng như kết quả mong đợi | **Pass** |
| `V2-317-BB-07` | Biên | len(columns & slot_columns) = 1 (1 cột slot tối thiểu) | self.event = event; stub current_slots_prefetch(event) -> slot_pf | column_prefetches({'start'}) | [slot_pf], gọi current_slots_prefetch đúng 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-317-BB-08` | Cận biên | len(columns & slot_columns) = 2 (min+1 cột slot) | self.event = event; stub current_slots_prefetch(event) -> slot_pf | column_prefetches({'start', 'end_date'}) | [slot_pf], vẫn chỉ gọi current_slots_prefetch đúng 1 lần | Đúng như kết quả mong đợi | **Pass** |
