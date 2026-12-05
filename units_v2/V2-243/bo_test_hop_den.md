# Bộ kiểm thử Hộp đen hợp nhất — V2-243 (`I18nMarkdownTextarea.format_output`)

- **File nguồn:** `src/pretalx/common/forms/widgets.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_243_I18nMarkdownTextarea_format_output.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `rendered_widgets` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `len = 0` (min), `len = 1` (max P1), `len = 2` (min P2).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `id_`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `rendered_widgets` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: danh sách có len <= 1 (0 hoặc 1 widget) → thêm class i18n-form-single-language; P2: danh sách có len >= 2 → không thêm class i18n-form-single-language | không có | `len = 0` (min), `len = 1` (max P1), `len = 2` (min P2) |
| `id_` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: chuỗi thường không có ký tự HTML đặc biệt; P2: chuỗi có ký tự HTML đặc biệt (<, >, ", &) → được escape(); P3: chuỗi rỗng "" | không có | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-243-BB-01` | Phân hoạch | rendered_widgets: P1; id_: P1 | Khởi tạo đối tượng self giả | format_output(["<textarea>en</textarea>"], "id_bio") | '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_bio"><textarea>en</textarea></div>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-243-BB-02` | Phân hoạch | rendered_widgets: P2; id_: P1 | Khởi tạo đối tượng self giả | format_output(["<textarea>en</textarea>", "<textarea>de</textarea>"], "id_bio") | '<div class="i18n-form-group i18n-markdown-group" id="id_bio"><textarea>en</textarea><textarea>de</textarea></div>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-243-BB-03` | Phân hoạch | rendered_widgets: P1; id_: P2 | Khởi tạo đối tượng self giả | format_output(["<textarea>en</textarea>"], 'id_"x"<y>&z') | '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_&quot;x&quot;&lt;y&gt;&amp;z"><textarea>en</textarea></div>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-243-BB-04` | Phân hoạch | rendered_widgets: P1; id_: P3 | Khởi tạo đối tượng self giả | format_output([], "") | '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id=""></div>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-243-BB-05` | Biên | len(rendered_widgets) = 0 (min, P1) | Khởi tạo đối tượng self giả | format_output([], "id_a") | '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_a"></div>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-243-BB-06` | Biên | len(rendered_widgets) = 1 (ngưỡng <= 1, max P1) | Khởi tạo đối tượng self giả | format_output(["<w1/>"], "id_a") | '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_a"><w1/></div>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-243-BB-07` | Cận biên | len(rendered_widgets) = 2 (ngưỡng 1 + 1, min P2) | Khởi tạo đối tượng self giả | format_output(["<w1/>", "<w2/>"], "id_a") | '<div class="i18n-form-group i18n-markdown-group" id="id_a"><w1/><w2/></div>' | Đúng như kết quả mong đợi | **Pass** |
