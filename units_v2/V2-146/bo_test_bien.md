# V2-146 · `CssWidget.get_context` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 197–206)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_146_CssWidget_get_context.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``attrs["id"]` (trong `context["widget"]["attrs"]`)`, ``subwidgets` & `self.widgets_names``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``attrs["aria-invalid"]` (trong `context["widget"]["attrs"]`)`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``attrs["id"]` (trong `context["widget"]["attrs"]`)` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `id` = 0 (`""`) vs ≥ 1 | Xét biên mạnh (OFAT) |
| ``subwidgets` & `self.widgets_names`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử = 0 (biên dưới), 1, 2 | Xét biên mạnh (OFAT) |
| ``attrs["aria-invalid"]` (trong `context["widget"]["attrs"]`)` | bool | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-146-BB-06 | Biên | `len(subwidgets) = len(widgets_names) = 0` (min, vòng lặp 0 lần) | `attrs={"id": "id_css"}`, `subwidgets=[]`, `widgets_names=[]` | `widget.get_context("css", None, attrs)` | Trả về context với `subwidgets == []`, không lỗi | Đúng như kết quả mong đợi | Pass |
| V2-146-BB-07 | Cận biên | `len(subwidgets) = len(widgets_names) = 1` (min+1, vòng lặp 1 lần) | `attrs={"id": "id_css"}`, `subwidgets=[{"attrs": {}}]`, `widgets_names=["_0"]` | `widget.get_context("css", None, attrs)` | `subwidgets[0]["attrs"]["id"] == "id_css_0"` | Đúng như kết quả mong đợi | Pass |
| V2-146-BB-08 | Cận biên | `len(subwidgets) = len(widgets_names) = 2` (min+2, vòng lặp 2 lần) | `attrs={"id": "id_css"}`, 2 subwidgets, `widgets_names=["", "_text"]` | `widget.get_context("css", None, attrs)` | `id` lần lượt là `"id_css"` và `"id_css_text"` | Đúng như kết quả mong đợi | Pass |
