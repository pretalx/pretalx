# Bộ kiểm thử Hộp đen hợp nhất — V2-174 (`SpeakerTable.__init__`)

- **File nguồn:** `src/pretalx/orga/tables/speaker.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_174_SpeakerTable___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `has_arrived_permission`, `self.has_update_permission`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `has_arrived_permission` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None → gọi self.has_event_permission('mark_arrived'); P2: True → gán trực tiếp, không gọi has_event_permission; P3: False → gán trực tiếp False, không gọi has_event_permission | không có | không có biên số – chỉ phân hoạch |
| `self.has_update_permission` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: True → giữ nguyên list(self.exclude); P2: False → cộng thêm list(self.sensitive_columns) vào self.exclude | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-174-BB-01` | Phân hoạch | has_arrived_permission: P1; has_update_permission: P1 | exclude=('a',), sensitive_columns=('email',), has_event_permission('mark_arrived') -> True | SpeakerTable(has_arrived_permission=None) | self.has_arrived_permission is True, self.exclude == ['a'], đã gọi has_event_permission('mark_arrived') | Đúng như kết quả mong đợi | **Pass** |
| `V2-174-BB-02` | Phân hoạch | has_arrived_permission: P2; has_update_permission: P2 | exclude=('a',), sensitive_columns=('email', 'phone'), has_update_permission=False | SpeakerTable(has_arrived_permission=True) | self.has_arrived_permission is True, không gọi has_event_permission, self.exclude == ['a', 'email', 'phone'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-174-BB-03` | Phân hoạch | has_arrived_permission: P3; has_update_permission: P1 | exclude=(), sensitive_columns=('email',), has_update_permission=True | SpeakerTable(has_arrived_permission=False) | self.has_arrived_permission is False, không gọi has_event_permission, self.exclude == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-174-BB-04` | Phân hoạch | has_arrived_permission: P1; has_update_permission: P2 | exclude=['x'], sensitive_columns=('email',), has_event_permission('mark_arrived') -> False, has_update_permission=False | SpeakerTable() | self.has_arrived_permission is False, đã gọi has_event_permission('mark_arrived'), self.exclude == ['x', 'email'] | Đúng như kết quả mong đợi | **Pass** |
