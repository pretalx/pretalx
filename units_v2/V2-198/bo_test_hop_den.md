# Bộ kiểm thử Hộp đen hợp nhất — V2-198 (`Review.display_score`)

- **File nguồn:** `src/pretalx/submission/models/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_198_Review_display_score.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.score` — Kiểu/bước: `float / Decimal (2 chữ số thập phân) (ε = 0.01)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: quanh 0 (`-0.01`, `0.00`, `0.01`) và quanh số nguyên 1 (`0.99`, `1.00`, `1.01`).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.score` | float / Decimal (2 chữ số thập phân) (ε = 0.01) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None → "×"; P2: số nguyên hoặc thập phân có phần thập phân = 0 → str(int(score)); P3: số thập phân có phần thập phân ≠ 0 → str(score) | P4: chuỗi không phải số → ValueError | quanh 0 (`-0.01`, `0.00`, `0.01`) và quanh số nguyên 1 (`0.99`, `1.00`, `1.01`) |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-198-BB-01` | Phân hoạch | self.score: P1 | self.score = None | Review.display_score.func(self) | × | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-02` | Phân hoạch | self.score: P2 (dương) | self.score = Decimal('3.00') | Review.display_score.func(self) | 3 | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-03` | Phân hoạch | self.score: P2 (âm) | self.score = -2.0 | Review.display_score.func(self) | -2 | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-04` | Phân hoạch | self.score: P3 (dương) | self.score = Decimal('2.5') | Review.display_score.func(self) | 2.5 | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-05` | Phân hoạch | self.score: P3 (âm) | self.score = Decimal('-0.75') | Review.display_score.func(self) | -0.75 | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-06` | Phân hoạch | self.score: P4 (Invalid) | self.score = 'abc' | Review.display_score.func(self) | Ném ValueError | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-07` | Cận biên | self.score = -0.01 (0 - 0.01) | self.score = Decimal('-0.01') | Review.display_score.func(self) | -0.01 | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-08` | Biên | self.score = 0.00 (biên 0) | self.score = Decimal('0.00') | Review.display_score.func(self) | 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-09` | Cận biên | self.score = 0.01 (0 + 0.01) | self.score = Decimal('0.01') | Review.display_score.func(self) | 0.01 | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-10` | Cận biên | self.score = 0.99 (1 - 0.01) | self.score = Decimal('0.99') | Review.display_score.func(self) | 0.99 | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-11` | Biên | self.score = 1.00 (biên nguyên 1) | self.score = Decimal('1.00') | Review.display_score.func(self) | 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-12` | Cận biên | self.score = 1.01 (1 + 0.01) | self.score = Decimal('1.01') | Review.display_score.func(self) | 1.01 | Đúng như kết quả mong đợi | **Pass** |
