# V2-146 · `CssWidget.get_context` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 197–206)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_146_CssWidget_get_context.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``attrs["id"]` (trong `context["widget"]["attrs"]`)`, ``subwidgets` & `self.widgets_names``, ``attrs["aria-invalid"]` (trong `context["widget"]["attrs"]`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``attrs["id"]` (trong `context["widget"]["attrs"]`)`, ``subwidgets` & `self.widgets_names``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `attrs["aria-invalid"]` (trong `context["widget"]["attrs"]`) | P1: có mặt → `has_error = True`; P2: vắng mặt → `has_error = False` | — | không có biên số |
| `attrs["id"]` (trong `context["widget"]["attrs"]`) | P1: chuỗi không rỗng → gán `id = f"{widget_id}{suffix}"` cho từng subwidget; P2: vắng mặt (`None`) hoặc `""` → giữ nguyên `subwidgets` | — | độ dài `id` = 0 (`""`) vs ≥ 1 |
| `subwidgets` & `self.widgets_names` | P1: cùng độ dài (`len(subwidgets) == len(widgets_names)`) | P2: khác độ dài khi `widget_id` truthy → `ValueError` | số phần tử = 0 (biên dưới), 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-146-BB-01 | `aria-invalid`: P2 (vắng); `id`: P1 (`"id_css"`); `subwidgets`: P1 (2 phần tử `["", "_text"]`) | `CssWidget()` với `super().get_context` trả về 2 subwidget và `attrs={"id": "id_css"}` | `widget.get_context("css", None, {"id": "id_css"})` | `has_error is False`; `subwidgets[0]["attrs"]["id"] == "id_css"`, `subwidgets[1]["attrs"]["id"] == "id_css_text"` | Đúng như kết quả mong đợi | Pass |
| V2-146-BB-02 | `aria-invalid`: P1 (có `"true"`); `id`: P1 (`"id_css"`) | `attrs={"id": "id_css", "aria-invalid": "true"}` | `widget.get_context("css", None, attrs)` | `has_error is True`; `subwidgets` được gán `id` tương ứng | Đúng như kết quả mong đợi | Pass |
| V2-146-BB-03 | `aria-invalid`: P2; `id`: P2 (không có `"id"`) | `attrs={}`, subwidgets có `attrs={"id": "orig"}` | `widget.get_context("css", None, {})` | `has_error is False`; `subwidget["attrs"]["id"]` giữ nguyên `"orig"` | Đúng như kết quả mong đợi | Pass |
| V2-146-BB-04 | `aria-invalid`: P2; `id`: P2 (`"id": ""`) | `attrs={"id": ""}`, subwidgets có `attrs={"id": "orig"}` | `widget.get_context("css", None, {"id": ""})` | `has_error is False`; không ghi đè `subwidget["attrs"]["id"]` | Đúng như kết quả mong đợi | Pass |
| V2-146-BB-05 | `id`: P1 (`"id_css"`); `subwidgets`: P2 (lệch độ dài với `widgets_names`) | `subwidgets` có 1 phần tử, `widgets_names` có 2 phần tử | `widget.get_context("css", None, {"id": "id_css"})` | Ném `ValueError` | Đúng như kết quả mong đợi | Pass |
