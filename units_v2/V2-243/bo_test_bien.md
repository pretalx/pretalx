# V2-243 · `I18nMarkdownTextarea.format_output` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 277–281)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_243_I18nMarkdownTextarea_format_output.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``rendered_widgets``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``id_``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``rendered_widgets`` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `len = 0` (min), `len = 1` (max P1), `len = 2` (min P2) | Xét biên mạnh (OFAT) |
| ``id_`` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-243-BB-05 | Biên | `len(rendered_widgets) = 0` (min, P1) | Khởi tạo đối tượng `self` giả | `format_output([], "id_a")` | `'<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_a"></div>'` | Đúng như kết quả mong đợi | Pass |
| V2-243-BB-06 | Biên | `len(rendered_widgets) = 1` (ngưỡng `<= 1`, max P1) | Khởi tạo đối tượng `self` giả | `format_output(["<w1/>"], "id_a")` | `'<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_a"><w1/></div>'` | Đúng như kết quả mong đợi | Pass |
| V2-243-BB-07 | Cận biên | `len(rendered_widgets) = 2` (ngưỡng `1 + 1`, min P2) | Khởi tạo đối tượng `self` giả | `format_output(["<w1/>", "<w2/>"], "id_a")` | `'<div class="i18n-form-group i18n-markdown-group" id="id_a"><w1/><w2/></div>'` | Đúng như kết quả mong đợi | Pass |
