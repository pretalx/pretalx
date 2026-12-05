# Bộ kiểm thử Hộp đen hợp nhất — V2-394 (`Submission.does_accept_feedback`)

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_394_Submission_does_accept_feedback.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.slot.start` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `slot.start == now()`, `now() - 1s`, `now() + 1s`.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.slot`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.slot` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None; P2: đối tượng slot hợp lệ | - | Không có biên số – chỉ phân hoạch |
| `self.slot.start` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None; P2: datetime < now() (quá khứ); P3: datetime >= now() (hiện tại / tương lai) | - | `slot.start == now()`, `now() - 1s`, `now() + 1s` |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-394-BB-01` | Phân hoạch | slot: P1 | now() = 2026-06-01 12:00:00 | slot=None | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-394-BB-02` | Phân hoạch | slot: P2; slot.start: P1 | now() = 2026-06-01 12:00:00 | slot.start=None | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-394-BB-03` | Phân hoạch | slot: P2; slot.start: P2 | now() = 2026-06-01 12:00:00 | slot.start=2026-06-01 10:00:00 | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-394-BB-04` | Phân hoạch | slot: P2; slot.start: P3 | now() = 2026-06-01 12:00:00 | slot.start=2026-06-01 14:00:00 | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-394-BB-05` | Biên | slot.start == now() (2026-06-01 12:00:00) | now() = 2026-06-01 12:00:00 | slot.start=2026-06-01 12:00:00 | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-394-BB-06` | Cận biên | slot.start = now() - 1 giây (2026-06-01 11:59:59) | now() = 2026-06-01 12:00:00 | slot.start=2026-06-01 11:59:59 | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-394-BB-07` | Cận biên | slot.start = now() + 1 giây (2026-06-01 12:00:01) | now() = 2026-06-01 12:00:00 | slot.start=2026-06-01 12:00:01 | False | Đúng như kết quả mong đợi | **Pass** |
