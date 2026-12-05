# Bộ kiểm thử Hộp đen hợp nhất — V2-094 (`ScheduleData.__init__`)

- **File nguồn:** `src/pretalx/schedule/interfaces/exporters.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_094_ScheduleData___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `with_tags`, `with_accepted`, `with_breaks`, `talks_filter`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `with_tags` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: None (không gán lên instance); P2: khác None (True hoặc False | gán self.with_tags) | — |
| `with_accepted` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: None (không gán lên instance); P2: khác None (True hoặc False | gán self.with_accepted) | — |
| `with_breaks` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: None (không gán lên instance); P2: khác None (True hoặc False | gán self.with_breaks) | — |
| `talks_filter` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None (không gán lên instance); P2: khác None (vd. {"track": 1} hoặc {}, gán self.talks_filter) | — | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-094-BB-01` | Phân hoạch | with_tags: P1; with_accepted: P1; with_breaks: P1; talks_filter: P1 | Stub BaseExporter.__init__ | ScheduleData(schedule) | Gọi super().__init__(schedule), không ghi đè bất kỳ thuộc tính nào vào instance.__dict__ | Đúng như kết quả mong đợi | **Pass** |
| `V2-094-BB-02` | Phân hoạch | with_tags: P2 (True); with_accepted: P2 (True); with_breaks: P2 (True); talks_filter: P2 ({"track": 1}) | Stub BaseExporter.__init__ | ScheduleData(schedule, with_accepted=True, with_breaks=True, talks_filter={"track": 1}, with_tags=True) | Gọi super().__init__(schedule), cả 4 thuộc tính đều được gán đúng giá trị trên instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-094-BB-03` | Phân hoạch | with_tags: P2 (False); with_accepted: P2 (False); with_breaks: P2 (False); talks_filter: P2 ({}) | Giá trị falsy nhưng khác None | ScheduleData(schedule, with_accepted=False, with_breaks=False, talks_filter={}, with_tags=False) | Cả 4 thuộc tính vẫn được gán (False, False, {}, False) do kiểm tra is not None | Đúng như kết quả mong đợi | **Pass** |
| `V2-094-BB-04` | Phân hoạch | Hỗn hợp: with_tags: P2 (True), with_accepted: P1 (None), with_breaks: P2 (False), talks_filter: P1 (None) | Stub BaseExporter.__init__ | ScheduleData(schedule, with_breaks=False, with_tags=True) | Chỉ gán with_tags=True và with_breaks=False vào instance.__dict__; không ghi đè with_accepted, talks_filter | Đúng như kết quả mong đợi | **Pass** |
