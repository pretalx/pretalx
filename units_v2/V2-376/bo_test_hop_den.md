# Bộ kiểm thử Hộp đen hợp nhất — V2-376 (`Schedule.previous_schedule`)

- **File nguồn:** `src/pretalx/schedule/models/schedule.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_376_Schedule_previous_schedule.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.published` — Kiểu/bước: `int / miền có thứ tự (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: published của bản khác: self-1s, =self, self+1s.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `các schedule khác của event`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.published` | int / miền có thứ tự (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None (WIP); P2: có thời điểm | - | published của bản khác: self-1s, =self, self+1s |
| `các schedule khác của event` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có bản publish trước; P2: không có | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U387-BB-01` | Phân hoạch | published: P1; others: P1 | v1 (t1), v2 (t2>t1), WIP | wip.previous_schedule | v2 | Đúng như kết quả mong đợi | **Pass** |
| `U387-BB-02` | Phân hoạch | published: P2; others: P2 | v1 là bản đầu tiên (chỉ có thêm WIP) | v1.previous_schedule | None | Đúng như kết quả mong đợi | **Pass** |
| `U387-BB-03` | Biên | published khác = self | v1.published == v2.published | v2.previous_schedule | None (published__lt nghiêm ngặt) | Đúng như kết quả mong đợi | **Pass** |
| `U387-BB-04` | Cận biên | published khác = self-1s | v1.published = v2.published - 1s | v2.previous_schedule | v1 | Đúng như kết quả mong đợi | **Pass** |
| `U387-BB-05` | Cận biên | published khác = self+1s | v1.published = v2.published + 1s (không bản nào khác) | v2.previous_schedule | None | Đúng như kết quả mong đợi | **Pass** |
