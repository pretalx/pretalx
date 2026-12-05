# Bộ kiểm thử Hộp đen hợp nhất — V2-384 (`ReviewScoreCategoryForm.get_label_fields`)

- **File nguồn:** `src/pretalx/submission/interfaces/forms/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_384_ReviewScoreCategoryForm_get_label_fields.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.label_fields` — Kiểu/bước: `float / Decimal (2 chữ số thập phân) (ε = 0.01)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `self.label_fields`: 0 (biên dưới), 1 (cận biên), 2 (nhiều phần tử).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `trường self[f"value_{id}"], self[f"label_{id}"]`, `trường `self[f"value_{id}"]`, `self[f"label_{id}"]``.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.label_fields` | float / Decimal (2 chữ số thập phân) (ε = 0.01) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng []; P2: có >= 1 phần tử {"score": obj(id=...)} | - | độ dài `self.label_fields`: 0 (biên dưới), 1 (cận biên), 2 (nhiều phần tử) |
| `trường self[f"value_{id}"], self[f"label_{id}"]` | float / Decimal (ε = 0.01) | giá trị giữa miền (2 chữ số thập phân) | P1: tồn tại đủ cả hai khóa cho mọi score_id | P2: thiếu khóa value_{id} hoặc label_{id} -> KeyError | không có biên số – chỉ phân hoạch |
| `trường `self[f"value_{id}"]`, `self[f"label_{id}"]`` | float / Decimal (2 chữ số thập phân) | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-384-BB-01` | Phân hoạch | self.label_fields: P1 | self.label_fields = [] | list(ReviewScoreCategoryForm.get_label_fields(fake_self)) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-384-BB-02` | Phân hoạch | self.label_fields: P2; trường: P1 | label_fields có 2 score (id=10, id=20), self có đủ value_10/label_10/value_20/label_20 | list(ReviewScoreCategoryForm.get_label_fields(fake_self)) | [(v10, l10), (v20, l20)] | Đúng như kết quả mong đợi | **Pass** |
| `V2-384-BB-03` | Phân hoạch | self.label_fields: P2; trường: P2 | label_fields có score id=99, self thiếu "label_99" | list(ReviewScoreCategoryForm.get_label_fields(fake_self)) | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
| `V2-384-BB-04` | Biên | len(self.label_fields) = 0 (biên dưới vòng lặp) | fields = {} | self.label_fields = [] | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-384-BB-05` | Cận biên | len(self.label_fields) = 1 (min + 1) | fields = {"value_1": "v1", "label_1": "l1"} | self.label_fields = [{"score": obj(id=1)}] | [("v1", "l1")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-384-BB-06` | Cận biên | len(self.label_fields) = 2 (min + 2) | fields có đủ cặp cho id=1 và id=2 | self.label_fields gồm 2 phần tử id=1, id=2 | [("v1", "l1"), ("v2", "l2")] | Đúng như kết quả mong đợi | **Pass** |
