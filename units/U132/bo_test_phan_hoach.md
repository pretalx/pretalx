# U132 · `get_language_from_query` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/middleware/locale.py` (dòng 22–38)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U132_get_language_from_query.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.GET['lang'] | P1: mã nằm trong supported (không phân biệt hoa thường); P2: biến thể chuẩn hoá được (de-at -> de); P3: khớp theo tiền tố (pt -> pt-br, de-xx -> de-formal) | P4: vắng mặt; P5: chuỗi rỗng; P6: mã không khớp gì | không có biên số – chỉ phân hoạch |
| supported | P1: danh sách mã không rỗng | P2: danh sách rỗng | không có biên số – chỉ phân hoạch |
| request.COOKIES[LANGUAGE_COOKIE_NAME] | P1: được ghi khi trả về mã; P2: không đổi khi trả None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U132-BB-01 | request.GET['lang']: P1; supported: P1; request.COOKIES[LANGUAGE_COOKIE_NAME]: P1 | supported=['en','de'] | GET ?lang=DE | Trả 'de' (đã lower); request.COOKIES['pretalx_language']=='de' | Đúng như kết quả mong đợi | Pass |
| U132-BB-02 | request.GET['lang']: P2; supported: P1; request.COOKIES[LANGUAGE_COOKIE_NAME]: P1 | supported=['en','de'] | GET ?lang=de-AT | Trả 'de'; request.COOKIES['pretalx_language']=='de' | Đúng như kết quả mong đợi | Pass |
| U132-BB-03 | request.GET['lang']: P3; supported: P1; request.COOKIES[LANGUAGE_COOKIE_NAME]: P1 | supported=['en','pt-br'] | GET ?lang=pt | Trả 'pt-br' (khớp tiền tố); request.COOKIES['pretalx_language']=='pt-br' | Đúng như kết quả mong đợi | Pass |
| U132-BB-04 | request.GET['lang']: P4; supported: P1; request.COOKIES[LANGUAGE_COOKIE_NAME]: P2 | supported=['en','de'] | GET không có lang | Trả None; COOKIES không đổi | Đúng như kết quả mong đợi | Pass |
| U132-BB-05 | request.GET['lang']: P5; supported: P1; request.COOKIES[LANGUAGE_COOKIE_NAME]: P2 | supported=['en','de'] | GET ?lang= | Trả None; COOKIES không đổi | Đúng như kết quả mong đợi | Pass |
| U132-BB-06 | request.GET['lang']: P6; supported: P1; request.COOKIES[LANGUAGE_COOKIE_NAME]: P2 | supported=['en','de'] | GET ?lang=xx | Trả None; COOKIES không có pretalx_language mới | Đúng như kết quả mong đợi | Pass |
| U132-BB-07 | request.GET['lang']: P1; supported: P2; request.COOKIES[LANGUAGE_COOKIE_NAME]: P2 | supported=[] | GET ?lang=en | Trả None; COOKIES không đổi | Đúng như kết quả mong đợi | Pass |
