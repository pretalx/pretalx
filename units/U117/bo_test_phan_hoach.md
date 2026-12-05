# U117 · `EventMiddleware._select_locale` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/middleware/event.py` (dòng 269–294)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U117_EventMiddleware__select_locale.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.event | P1: có (supported=event.locales); P2: None (supported=LANGUAGES_INFORMATION) | - | không có biên số – chỉ phân hoạch |
| nguồn ngôn ngữ (ưu tiên) | P1: ?lang hợp lệ; P2: user.locale; P3: cookie; P4: Accept-Language; P5: event.locale; P6: settings.LANGUAGE_CODE | P7: ?lang không thuộc supported (bị bỏ qua) | không có biên số – chỉ phân hoạch |
| nguồn timezone | P1: event.timezone; P2: user.timezone (đã đăng nhập, không event); P3: settings.TIME_ZONE | P4: tên timezone không tồn tại (ZoneInfoNotFoundError) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U117-BB-01 | request.event: P1; nguồn ngôn ngữ (ưu tiên): P1; nguồn timezone: P1 | event locales=['en','de'], locale='en', timezone='Europe/Berlin' | GET /democon/?lang=de | translation.get_language()=='de'; request.LANGUAGE_CODE=='de'; request.timezone=='Europe/Berlin'; timezone.get_current_timezone_name()=='Europe/Berlin' | Đúng như kết quả mong đợi | Pass |
| U117-BB-02 | request.event: P2; nguồn ngôn ngữ (ưu tiên): P2; nguồn timezone: P2 | không event; user đăng nhập locale='de', timezone='Asia/Ho_Chi_Minh'; không ?lang | GET /orga/event/ | request.LANGUAGE_CODE=='de'; request.timezone=='Asia/Ho_Chi_Minh' | Đúng như kết quả mong đợi | Pass |
| U117-BB-03 | request.event: P1; nguồn ngôn ngữ (ưu tiên): P3 | event locales ['en','de']; user ẩn danh; cookie pretalx_language='de' | GET /democon/ | request.LANGUAGE_CODE=='de' | Đúng như kết quả mong đợi | Pass |
| U117-BB-04 | request.event: P1; nguồn ngôn ngữ (ưu tiên): P4 | event locales ['en','de'], locale='en'; user ẩn danh, không cookie | GET /democon/ với Accept-Language: 'de-DE,de;q=0.9' | request.LANGUAGE_CODE=='de' | Đúng như kết quả mong đợi | Pass |
| U117-BB-05 | request.event: P1; nguồn ngôn ngữ (ưu tiên): P5 | event locales ['en','de'], event.locale='de'; user ẩn danh, không cookie, không Accept-Language | GET /democon/ | request.LANGUAGE_CODE=='de' | Đúng như kết quả mong đợi | Pass |
| U117-BB-06 | request.event: P2; nguồn ngôn ngữ (ưu tiên): P6; nguồn timezone: P3 | không event; user ẩn danh; LANGUAGE_CODE='en'; TIME_ZONE='UTC'; không có nguồn ngôn ngữ khác | GET / | request.LANGUAGE_CODE=='en'; request.timezone=='UTC' | Đúng như kết quả mong đợi | Pass |
| U117-BB-07 | request.event: P1; nguồn ngôn ngữ (ưu tiên): P7; nguồn timezone: P1 | event locales ['en','de'], event.locale='en'; user ẩn danh, không cookie, không Accept-Language | GET /democon/?lang=fr | Bỏ qua 'fr'; request.LANGUAGE_CODE=='en' (fallback event) | Đúng như kết quả mong đợi | Pass |
| U117-BB-08 | request.event: P1; nguồn ngôn ngữ (ưu tiên): P5; nguồn timezone: P4 | event.timezone='Mars/Base' (giả lập dữ liệu sai), event.locale='en' | GET /democon/ | Không ném lỗi; timezone không được kích hoạt; request.timezone không được gán [NGHI LỖI: request.timezone thiếu, mã phía sau truy cập sẽ AttributeError] | Đúng như kết quả mong đợi | Pass |
