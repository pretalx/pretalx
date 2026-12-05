# U130 · `LocaleSet.get` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/locale.py` (dòng 17–42)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U130_LocaleSet_get.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| GET locale | P1: thuộc settings.LANGUAGES | P2: không thuộc/thiếu | không có biên số – chỉ phân hoạch |
| user đăng nhập | P1: có; P2: anonymous | - | không có biên số – chỉ phân hoạch |
| request.event + speaker profile | P1: có event và profile; P2: có event không profile; P3: không event | - | không có biên số – chỉ phân hoạch |
| next url | P1: có next hợp lệ; P2: không có → '/' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U130-BB-01 | GET locale: P1; user đăng nhập: P1; request.event + speaker profile: P1; next url: P1 | user đăng nhập có speaker profile trong event | GET ?locale=de&next=/event/ | Redirect tới '/event/'; user.locale=='de' lưu DB; profile.locale=='de' (update_fields=['locale']); cookie LANGUAGE_COOKIE_NAME='de' | Đúng như kết quả mong đợi | Pass |
| U130-BB-02 | GET locale: P1; user đăng nhập: P2; next url: P2 | anonymous | GET ?locale=de | Redirect tới '/'; cookie LANGUAGE_COOKIE_NAME='de', max_age=315360000 giây (10 năm), domain=SESSION_COOKIE_DOMAIN | Đúng như kết quả mong đợi | Pass |
| U130-BB-03 | GET locale: P1; user đăng nhập: P1; request.event + speaker profile: P2; next url: P2 | user đăng nhập, event có nhưng user không có profile ở event | GET ?locale=de | Redirect '/'; user.locale=='de'; không tạo profile mới (create=False); có cookie | Đúng như kết quả mong đợi | Pass |
| U130-BB-04 | GET locale: P1; user đăng nhập: P1; request.event + speaker profile: P3; next url: P1 | request không có event, user đăng nhập | GET ?locale=fr&next=/orga/ | Redirect '/orga/'; user.locale=='fr'; không truy cập profile; có cookie 'fr' | Đúng như kết quả mong đợi | Pass |
| U130-BB-05 | GET locale: P2; user đăng nhập: P2; next url: P2 | anonymous | GET ?locale=xx | Redirect 302 tới '/', không set cookie ngôn ngữ | Đúng như kết quả mong đợi | Pass |
