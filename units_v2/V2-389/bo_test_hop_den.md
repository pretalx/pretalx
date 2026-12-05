# Bộ kiểm thử Hộp đen hợp nhất — V2-389 (`ReviewPhase.clean`)

- **File nguồn:** `src/pretalx/submission/models/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_389_ReviewPhase_clean.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.start` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `start == end`, `end = start - 1s`, `end = start + 1s`.
  - `self.end` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `end == start`, `end = start - 1s`, `end = start + 1s`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.start` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None; P2: datetime với start <= end (hoặc end is None) | P3: datetime với start > end (khi end khác None) | `start == end`, `end = start - 1s`, `end = start + 1s` |
| `self.end` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None; P2: datetime với end >= start (hoặc start is None) | P3: datetime với end < start (khi start khác None) | `end == start`, `end = start - 1s`, `end = start + 1s` |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-389-BB-01` | Phân hoạch | start: P1; end: P1 | super().clean được stub | start=None, end=None | Không lỗi, trả về None, gọi super().clean() | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-02` | Phân hoạch | start: P2; end: P1 | super().clean được stub | start=2026-06-01 12:00:00, end=None | Không lỗi, trả về None, gọi super().clean() | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-03` | Phân hoạch | start: P1; end: P2 | super().clean được stub | start=None, end=2026-06-02 12:00:00 | Không lỗi, trả về None, gọi super().clean() | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-04` | Phân hoạch | start: P2; end: P2 | super().clean được stub | start=2026-06-01 12:00:00, end=2026-06-05 12:00:00 | Không lỗi, trả về None, gọi super().clean() | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-05` | Phân hoạch | start: P3; end: P3 | super().clean được stub | start=2026-06-05 12:00:00, end=2026-06-01 12:00:00 | ValidationError tại trường "end" với thông báo "The end of a phase has to be after its start." | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-06` | Biên | end == start (2026-06-01 12:00:00) | super().clean được stub | start=2026-06-01 12:00:00, end=2026-06-01 12:00:00 | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-07` | Cận biên | end = start - 1 giây (2026-06-01 11:59:59) | super().clean được stub | start=2026-06-01 12:00:00, end=2026-06-01 11:59:59 | ValidationError tại trường "end" | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-08` | Cận biên | end = start + 1 giây (2026-06-01 12:00:01) | super().clean được stub | start=2026-06-01 12:00:00, end=2026-06-01 12:00:01 | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
