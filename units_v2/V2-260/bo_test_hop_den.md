# Bộ kiểm thử Hộp đen hợp nhất — V2-260 (`MultiChoiceFilter.get_widget`)

- **File nguồn:** `src/pretalx/common/tables/filters.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_260_MultiChoiceFilter_get_widget.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.choices` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `len(self.choices)`: 0 (biên dưới), 1 (cận biên dưới); `choice.count`: 0, 1.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.with_counts`, `self.label`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.with_counts` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True → SelectMultipleWithCount kèm CountableOption; P2: False → EnhancedSelectMultiple | không có | Không có biên số – chỉ phân hoạch |
| `self.label` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: chuỗi không rỗng → attrs["title"] = str(label); P2: None hoặc "" → attrs["title"] = "" | không có | Không có biên số – chỉ phân hoạch |
| `self.choices` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: danh sách rỗng []; P2: danh sách có lựa chọn với count > 0; P3: danh sách có lựa chọn với count = None (chuyển thành 0 khi with_counts=True) | không có | `len(self.choices)`: 0 (biên dưới), 1 (cận biên dưới); `choice.count`: 0, 1 |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-260-BB-01` | Phân hoạch | with_counts: P1; label: P1; choices: P2 | self._colors() -> "color" | with_counts=True, label="Track", choices=[FilterChoice("t1", "Main", count=5)] | Trả về SelectMultipleWithCount, attrs={"title": "Track", "data-deferred": "true"}, widget.choices == [("t1", CountableOption("Main", 5))] | Đúng như kết quả mong đợi | **Pass** |
| `V2-260-BB-02` | Phân hoạch | with_counts: P1; label: P2; choices: P3 | self._colors() -> None | with_counts=True, label=None, choices=[FilterChoice("t2", "Other", count=None)] | Trả về SelectMultipleWithCount, attrs["title"] == "", widget.choices[0][1].count == 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-260-BB-03` | Phân hoạch | with_counts: P2; label: P1; choices: P2 | self._colors() -> None | with_counts=False, label="State", choices=[FilterChoice("acc", "Accepted", count=3)] | Trả về EnhancedSelectMultiple, attrs={"title": "State", "data-deferred": "true"}, widget.choices == [("acc", "Accepted")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-260-BB-04` | Phân hoạch | with_counts: P2; label: P2; choices: P1 | self._colors() -> None | with_counts=False, label="", choices=[] | Trả về EnhancedSelectMultiple, attrs["title"] == "", widget.choices == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-260-BB-05` | Biên | len(self.choices) = 0 (with_counts=True) | self._colors() -> None | with_counts=True, label="Tags", choices=[] | Trả về SelectMultipleWithCount, widget.choices == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-260-BB-06` | Cận biên | len(self.choices) = 1, choice.count = 0 (biên dưới count) | self._colors() -> None | with_counts=True, label="Tags", choices=[FilterChoice("a", "Alpha", count=0)] | len(widget.choices) == 1, widget.choices[0][1].count == 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-260-BB-07` | Cận biên | len(self.choices) = 1, choice.count = 1 (cận biên dưới count) | self._colors() -> None | with_counts=True, label="Tags", choices=[FilterChoice("a", "Alpha", count=1)] | len(widget.choices) == 1, widget.choices[0][1].count == 1 | Đúng như kết quả mong đợi | **Pass** |
