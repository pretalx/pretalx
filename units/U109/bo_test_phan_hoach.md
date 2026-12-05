# U109 · `_resolve_fonts` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/cards.py` (dòng 165–201)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U109_resolve_fonts.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event | P1: None; P2: có event | - | không có biên số – chỉ phân hoạch |
| display_settings['heading_font'] | P1: ''/thiếu; P2: tên có trong get_fonts(event); P3: tên không có trong fonts | - | không có biên số – chỉ phân hoạch |
| biến thể heading đăng ký được | P1: regular+bold; P2: chỉ regular; P3: không có regular | - | không có biên số – chỉ phân hoạch |
| display_settings['text_font'] | P1: ''/thiếu; P2: có trong fonts; P3: không có | - | không có biên số – chỉ phân hoạch |
| biến thể text đăng ký được | P1: regular+italic; P2: chỉ regular; P3: không regular | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U109-BB-01 | event: P1 | - | event=None | ('Titillium-Bold','Muli','Muli-Italic') | Đúng như kết quả mong đợi | Pass |
| U109-BB-02 | event: P2; heading_font: P1; text_font: P1 | event display_settings={} | event | ('Titillium-Bold','Muli','Muli-Italic') | Đúng như kết quả mong đợi | Pass |
| U109-BB-03 | event: P2; heading_font: P2; biến thể heading: P1; text_font: P2; biến thể text: P1 | plugin font 'Foo' regular+bold, 'Bar' regular+italic (file truetype hợp lệ); heading_font='Foo', text_font='Bar' | event | ('Foo-Bold','Bar','Bar-Italic') | Đúng như kết quả mong đợi | Pass |
| U109-BB-04 | event: P2; heading_font: P2; biến thể heading: P2; text_font: P2; biến thể text: P2 | Foo chỉ regular, Bar chỉ regular; heading_font='Foo', text_font='Bar' | event | ('Foo','Bar','Bar') | Đúng như kết quả mong đợi | Pass |
| U109-BB-05 | event: P2; heading_font: P2; biến thể heading: P3; text_font: P2; biến thể text: P3 | Foo chỉ bold (không regular), Bar chỉ italic (không regular); heading_font='Foo', text_font='Bar' | event | Giữ mặc định ('Titillium-Bold','Muli','Muli-Italic') | Đúng như kết quả mong đợi | Pass |
| U109-BB-06 | event: P2; heading_font: P3; text_font: P3 | heading_font='Unknown', text_font='Nope' không có trong get_fonts(event) | event | Mặc định ('Titillium-Bold','Muli','Muli-Italic') | Đúng như kết quả mong đợi | Pass |
