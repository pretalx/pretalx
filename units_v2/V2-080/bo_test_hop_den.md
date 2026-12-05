# Bộ kiểm thử Hộp đen hợp nhất — V2-080 (`EventForm.__init__`)

- **File nguồn:** `src/pretalx/event/interfaces/forms/event.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_080_EventForm___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `get_fonts(instance)` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số font: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `is_administrator`, `feature_flag show_featured`, `instance.custom_domain`, `settings.LANGUAGES / visible + plugin_locales`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `is_administrator` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: True; P2: False/không truyền (mặc định False) | - | Không có biên số – chỉ phân hoạch |
| `feature_flag show_featured` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: 'never' (xoá field featured_sessions_text); P2: khác 'never' | - | Không có biên số – chỉ phân hoạch |
| `instance.custom_domain` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: rỗng; P2: có domain | - | Không có biên số – chỉ phân hoạch |
| `settings.LANGUAGES / visible + plugin_locales` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: ngôn ngữ visible; P2: không visible nhưng nằm trong plugin_locales; P3: không visible, không trong plugin_locales (bị loại) | - | Không có biên số – chỉ phân hoạch |
| `get_fonts(instance)` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng (xoá heading_font/text_font); P2: có ≥1 font | - | số font: 0, 1, 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U106-BB-01` | Phân hoạch | is_administrator: P1; feature_flag show_featured: P1; instance.custom_domain: P1; settings.LANGUAGES / visible + plugin_locales: P1; get_fonts(instance): P1 | event không custom_domain; feature_flags['show_featured']='never'; LANGUAGES chứa 'en' (visible); get_fonts trả {} | EventForm(instance=event, is_administrator=True) | fields['slug'].disabled == False, help_text slug giữ mặc định; 'featured_sessions_text' không có trong fields; slug widget không có addon_before custom domain; choices locales chứa 'en'; 'heading_font' và 'text_font' bị xoá; initial['locales']==event.locales | Đúng như kết quả mong đợi | **Pass** |
| `U106-BB-02` | Phân hoạch | is_administrator: P2; feature_flag show_featured: P2; instance.custom_domain: P2; settings.LANGUAGES / visible + plugin_locales: P2; get_fonts(instance): P2 | event.custom_domain='https://conf.example.org'; show_featured='always'; LANGUAGES_INFORMATION['xx']['visible']=False, 'xx' trong event.plugin_locales; get_fonts trả {'Roboto':...} | EventForm(instance=event) | fields['slug'].disabled == True, help_text slug = 'Please contact your administrator if you need to change the short name of your event.'; 'featured_sessions_text' có trong fields, help_text show_featured chứa 'href="<event.urls.featured>"'; slug addon_before == 'https://conf.example.org/'; choices locales chứa 'xx'; heading_font.choices == [('', 'Titillium Web (Default)'), ('Roboto','Roboto')], widget FontSelect | Đúng như kết quả mong đợi | **Pass** |
| `U106-BB-03` | Phân hoạch | is_administrator: P1; feature_flag show_featured: P2; instance.custom_domain: P1; settings.LANGUAGES / visible + plugin_locales: P3; get_fonts(instance): P1 | LANGUAGES_INFORMATION['yy']['visible']=False, 'yy' không trong plugin_locales; get_fonts trả {} | EventForm(instance=event, is_administrator=True) | choices của locales không chứa 'yy'; 'featured_sessions_text' có trong fields | Đúng như kết quả mong đợi | **Pass** |
| `U106-BB-04` | Biên | fonts: 0 | get_fonts trả {} | EventForm(instance=event) | 'heading_font' và 'text_font' bị xoá khỏi fields | Đúng như kết quả mong đợi | **Pass** |
| `U106-BB-05` | Biên | fonts: 1 | get_fonts trả {'Roboto':...} | EventForm(instance=event) | heading_font.choices == [('', 'Titillium Web (Default)'), ('Roboto','Roboto')]; text_font.choices == [('', 'Muli (Default)'), ('Roboto','Roboto')]; widget là FontSelect | Đúng như kết quả mong đợi | **Pass** |
| `U106-BB-06` | Cận biên | fonts: 2 | get_fonts trả {'Zilla':..., 'Arial':...} | EventForm(instance=event) | choices sau phần tử mặc định được sắp xếp: [('Arial','Arial'),('Zilla','Zilla')] | Đúng như kết quả mong đợi | **Pass** |
