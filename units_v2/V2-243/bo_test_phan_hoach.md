# V2-243 · `I18nMarkdownTextarea.format_output` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 277–281)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_243_I18nMarkdownTextarea_format_output.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``rendered_widgets``, ``id_``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``rendered_widgets``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `rendered_widgets` | P1: danh sách có `len <= 1` (0 hoặc 1 widget) → thêm class `i18n-form-single-language`; P2: danh sách có `len >= 2` → không thêm class `i18n-form-single-language` | không có | `len = 0` (min), `len = 1` (max P1), `len = 2` (min P2) |
| `id_` | P1: chuỗi thường không có ký tự HTML đặc biệt; P2: chuỗi có ký tự HTML đặc biệt (`<`, `>`, `"`, `&`) → được `escape()`; P3: chuỗi rỗng `""` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-243-BB-01 | `rendered_widgets`: P1; `id_`: P1 | Khởi tạo đối tượng `self` giả | `format_output(["<textarea>en</textarea>"], "id_bio")` | `'<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_bio"><textarea>en</textarea></div>'` | Đúng như kết quả mong đợi | Pass |
| V2-243-BB-02 | `rendered_widgets`: P2; `id_`: P1 | Khởi tạo đối tượng `self` giả | `format_output(["<textarea>en</textarea>", "<textarea>de</textarea>"], "id_bio")` | `'<div class="i18n-form-group i18n-markdown-group" id="id_bio"><textarea>en</textarea><textarea>de</textarea></div>'` | Đúng như kết quả mong đợi | Pass |
| V2-243-BB-03 | `rendered_widgets`: P1; `id_`: P2 | Khởi tạo đối tượng `self` giả | `format_output(["<textarea>en</textarea>"], 'id_"x"<y>&z')` | `'<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_&quot;x&quot;&lt;y&gt;&amp;z"><textarea>en</textarea></div>'` | Đúng như kết quả mong đợi | Pass |
| V2-243-BB-04 | `rendered_widgets`: P1; `id_`: P3 | Khởi tạo đối tượng `self` giả | `format_output([], "")` | `'<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id=""></div>'` | Đúng như kết quả mong đợi | Pass |
