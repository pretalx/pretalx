# U106 · `EventForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 191–248)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U106_EventForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `get_fonts(instance)`, `is_administrator`, `feature_flag show_featured`, `instance.custom_domain`, `settings.LANGUAGES / visible + plugin_locales`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`get_fonts(instance)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| is_administrator | P1: True; P2: False/không truyền (mặc định False) | - | không có biên số – chỉ phân hoạch |
| feature_flag show_featured | P1: 'never' (xoá field featured_sessions_text); P2: khác 'never' | - | không có biên số – chỉ phân hoạch |
| instance.custom_domain | P1: rỗng; P2: có domain | - | không có biên số – chỉ phân hoạch |
| settings.LANGUAGES / visible + plugin_locales | P1: ngôn ngữ visible; P2: không visible nhưng nằm trong plugin_locales; P3: không visible, không trong plugin_locales (bị loại) | - | không có biên số – chỉ phân hoạch |
| get_fonts(instance) | P1: rỗng (xoá heading_font/text_font); P2: có ≥1 font | - | số font: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U106-BB-01 | is_administrator: P1; feature_flag show_featured: P1; instance.custom_domain: P1; settings.LANGUAGES / visible + plugin_locales: P1; get_fonts(instance): P1 | event không custom_domain; feature_flags['show_featured']='never'; LANGUAGES chứa 'en' (visible); get_fonts trả {} | EventForm(instance=event, is_administrator=True) | fields['slug'].disabled == False, help_text slug giữ mặc định; 'featured_sessions_text' không có trong fields; slug widget không có addon_before custom domain; choices locales chứa 'en'; 'heading_font' và 'text_font' bị xoá; initial['locales']==event.locales | Đúng như kết quả mong đợi | Pass |
| U106-BB-02 | is_administrator: P2; feature_flag show_featured: P2; instance.custom_domain: P2; settings.LANGUAGES / visible + plugin_locales: P2; get_fonts(instance): P2 | event.custom_domain='https://conf.example.org'; show_featured='always'; LANGUAGES_INFORMATION['xx']['visible']=False, 'xx' trong event.plugin_locales; get_fonts trả {'Roboto':...} | EventForm(instance=event) | fields['slug'].disabled == True, help_text slug = 'Please contact your administrator if you need to change the short name of your event.'; 'featured_sessions_text' có trong fields, help_text show_featured chứa 'href="<event.urls.featured>"'; slug addon_before == 'https://conf.example.org/'; choices locales chứa 'xx'; heading_font.choices == [('', 'Titillium Web (Default)'), ('Roboto','Roboto')], widget FontSelect | Đúng như kết quả mong đợi | Pass |
| U106-BB-03 | is_administrator: P1; feature_flag show_featured: P2; instance.custom_domain: P1; settings.LANGUAGES / visible + plugin_locales: P3; get_fonts(instance): P1 | LANGUAGES_INFORMATION['yy']['visible']=False, 'yy' không trong plugin_locales; get_fonts trả {} | EventForm(instance=event, is_administrator=True) | choices của locales không chứa 'yy'; 'featured_sessions_text' có trong fields | Đúng như kết quả mong đợi | Pass |
