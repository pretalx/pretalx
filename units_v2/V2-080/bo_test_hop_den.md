# Kiểm thử Hộp đen hợp nhất — V2-080 (`EventForm.__init__`)

- **File nguồn:** `src/pretalx/event/interfaces/forms/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_080_EventForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số phông chữ trả về từ `get_fonts(instance)` | Số lượng phần tử (bước nhảy 1) | 3 phông | 0 (không có phông; không thể < 0), 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Quyền quản trị (`is_administrator`), Cờ tính năng `show_featured`, Tên miền riêng của sự kiện (`instance.custom_domain`), Trạng thái hiển thị ngôn ngữ hệ thống (`visible`), Ngôn ngữ trong danh sách plugin bật (`plugin_locales`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Quyền quản trị (`is_administrator`) | P1: `True`; P2: `False` hoặc không truyền (mặc định `False`) | — |
| Cờ tính năng `show_featured` | P1: `'never'` (xóa trường `featured_sessions_text`); P2: giá trị khác `'never'` | — |
| Tên miền riêng của sự kiện (`instance.custom_domain`) | P1: rỗng; P2: có tên miền | — |
| Trạng thái hiển thị ngôn ngữ hệ thống (`visible`) | P1: hiển thị (`True`); P2: ẩn (`False`) | — |
| Ngôn ngữ trong danh sách plugin bật (`plugin_locales`) | P1: có trong `plugin_locales`; P2: không có trong `plugin_locales` | — |
| Số phông chữ trả về từ `get_fonts(instance)` | P1: rỗng (xóa `heading_font` và `text_font`); P2: có ít nhất 1 phông | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-080-BB-01` | Phân hoạch | is_administrator: P1; show_featured: P1; custom_domain: P1; visible: P1; get_fonts: P1 | event không custom_domain; feature_flags['show_featured']='never'; LANGUAGES chứa 'en' (visible); get_fonts trả {} | EventForm(instance=event, is_administrator=True) | fields['slug'].disabled == False, help_text slug giữ mặc định; 'featured_sessions_text' không có trong fields; slug widget không có addon_before custom domain; choices locales chứa 'en'; 'heading_font' và 'text_font' bị xóa; initial['locales']==event.locales | Đúng như kết quả mong đợi | **Pass** |
| `V2-080-BB-02` | Phân hoạch | is_administrator: P2; show_featured: P2; custom_domain: P2; visible: P2; plugin_locales: P1; get_fonts: P2 | event.custom_domain='https://conf.example.org'; show_featured='always'; LANGUAGES_INFORMATION['xx']['visible']=False, 'xx' trong event.plugin_locales; get_fonts trả {'Roboto':...} | EventForm(instance=event) | fields['slug'].disabled == True, help_text slug = 'Please contact your administrator if you need to change the short name of your event.'; 'featured_sessions_text' có trong fields, help_text show_featured chứa 'href="<event.urls.featured>"'; slug addon_before == 'https://conf.example.org/'; choices locales chứa 'xx'; heading_font.choices == [('', 'Titillium Web (Default)'), ('Roboto','Roboto')], widget FontSelect | Đúng như kết quả mong đợi | **Pass** |
| `V2-080-BB-03` | Phân hoạch | is_administrator: P1; show_featured: P2; custom_domain: P1; visible: P2; plugin_locales: P2; get_fonts: P1 | LANGUAGES_INFORMATION['yy']['visible']=False, 'yy' không trong plugin_locales; get_fonts trả {} | EventForm(instance=event, is_administrator=True) | choices của locales không chứa 'yy'; 'featured_sessions_text' có trong fields | Đúng như kết quả mong đợi | **Pass** |
| `V2-080-BB-04` | Biên | số phông chữ = 0 | get_fonts trả {} | EventForm(instance=event) | 'heading_font' và 'text_font' bị xóa khỏi fields | Đúng như kết quả mong đợi | **Pass** |
| `V2-080-BB-05` | Cận biên | số phông chữ = 1 | get_fonts trả {'Roboto':...} | EventForm(instance=event) | heading_font.choices == [('', 'Titillium Web (Default)'), ('Roboto','Roboto')]; text_font.choices == [('', 'Muli (Default)'), ('Roboto','Roboto')]; widget là FontSelect | Đúng như kết quả mong đợi | **Pass** |
| `V2-080-BB-06` | Cận biên | số phông chữ = 2 | get_fonts trả {'Zilla':..., 'Arial':...} | EventForm(instance=event) | choices sau phần tử mặc định được sắp xếp: [('Arial','Arial'),('Zilla','Zilla')] | Đúng như kết quả mong đợi | **Pass** |
