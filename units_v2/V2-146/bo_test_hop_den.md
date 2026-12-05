# Bộ kiểm thử Hộp đen hợp nhất — V2-146 (`CssWidget.get_context`)

- **File nguồn:** `src/pretalx/common/forms/widgets.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_146_CssWidget_get_context.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `attrs["id"] (trong context["widget"]["attrs"])` — Kiểu/bước: `int (ε = 1)`, `nom`: `giá trị nguyên giữa miền hợp lệ`, Biên & cận biên: độ dài id = 0 ("") vs ≥ 1.
  - `subwidgets & self.widgets_names` — Kiểu/bước: `str / độ dài (ε = 1 ký tự)`, `nom`: `chuỗi hợp lệ giữa miền`, Biên & cận biên: số phần tử = 0 (biên dưới), 1, 2.
  - ``attrs["id"]` (trong `context["widget"]["attrs"]`)` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `id` = 0 (`""`) vs ≥ 1.
  - ``subwidgets` & `self.widgets_names`` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử = 0 (biên dưới), 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `attrs["aria-invalid"] (trong context["widget"]["attrs"])`, ``attrs["aria-invalid"]` (trong `context["widget"]["attrs"]`)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `attrs["aria-invalid"] (trong context["widget"]["attrs"])` | int (ε = 1) | giá trị nguyên giữa miền hợp lệ | P1: có mặt → has_error = True; P2: vắng mặt → has_error = False | — | không có biên số |
| `attrs["id"] (trong context["widget"]["attrs"])` | int (ε = 1) | giá trị nguyên giữa miền hợp lệ | P1: chuỗi không rỗng → gán id = f"{widget_id}{suffix}" cho từng subwidget; P2: vắng mặt (None) hoặc "" → giữ nguyên subwidgets | — | độ dài id = 0 ("") vs ≥ 1 |
| `subwidgets & self.widgets_names` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: cùng độ dài (len(subwidgets) == len(widgets_names)) | P2: khác độ dài khi widget_id truthy → ValueError | số phần tử = 0 (biên dưới), 1, 2 |
| ``attrs["id"]` (trong `context["widget"]["attrs"]`)` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | độ dài `id` = 0 (`""`) vs ≥ 1 |
| ``subwidgets` & `self.widgets_names`` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số phần tử = 0 (biên dưới), 1, 2 |
| ``attrs["aria-invalid"]` (trong `context["widget"]["attrs"]`)` | bool | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-146-BB-01` | Phân hoạch | aria-invalid: P2 (vắng); id: P1 ("id_css"); subwidgets: P1 (2 phần tử) | CssWidget() với super().get_context trả về 2 subwidget và attrs={"id": "id_css"} | widget.get_context("css", None, {"id": "id_css"}) | has_error is False; subwidgets[0]["attrs"]["id"] == "id_css", subwidgets[1]["attrs"]["id"] == "id_css_text" | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-02` | Phân hoạch | aria-invalid: P1 (có "true"); id: P1 ("id_css") | attrs={"id": "id_css", "aria-invalid": "true"} | widget.get_context("css", None, attrs) | has_error is True; subwidgets được gán id tương ứng | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-03` | Phân hoạch | aria-invalid: P2; id: P2 (không có "id") | attrs={}, subwidgets có attrs={"id": "orig"} | widget.get_context("css", None, {}) | has_error is False; subwidget["attrs"]["id"] giữ nguyên "orig" | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-04` | Phân hoạch | aria-invalid: P2; id: P2 ("id": "") | attrs={"id": ""}, subwidgets có attrs={"id": "orig"} | widget.get_context("css", None, {"id": ""}) | has_error is False; không ghi đè subwidget["attrs"]["id"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-05` | Phân hoạch | id: P1 ("id_css"); subwidgets: P2 (lệch độ dài) | subwidgets có 1 phần tử; widgets_names có 2 phần tử | widget.get_context("css", None, {"id": "id_css"}) | Ném ValueError | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-06` | Biên | len(subwidgets) = len(widgets_names) = 0 (min, vòng lặp 0 lần) | attrs={"id": "id_css"}, subwidgets=[], widgets_names=[] | widget.get_context("css", None, attrs) | Trả về context với subwidgets == [], không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-07` | Cận biên | len(subwidgets) = len(widgets_names) = 1 (min+1, vòng lặp 1 lần) | attrs={"id": "id_css"}, subwidgets=[{"attrs": {}}], widgets_names=["_0"] | widget.get_context("css", None, attrs) | subwidgets[0]["attrs"]["id"] == "id_css_0" | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-08` | Cận biên | len(subwidgets) = len(widgets_names) = 2 (min+2, vòng lặp 2 lần) | attrs={"id": "id_css"}, 2 subwidgets, widgets_names=["", "_text"] | widget.get_context("css", None, attrs) | id lần lượt là "id_css" và "id_css_text" | Đúng như kết quả mong đợi | **Pass** |
