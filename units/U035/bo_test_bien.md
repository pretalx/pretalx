# U035 · `orga_events` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/context_processors.py` (dòng 23–82)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U035_orga_events.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U035-BB-11 | Biên | request.path: '/orga/' (đúng mốc) | user đã đăng nhập; request không có event; không receiver nav_global | orga_events(request) với request.path='/orga/' | Coi là trang orga: trả về {'settings': settings, 'nav_global': []} | Đúng như kết quả mong đợi | Pass |
| U035-BB-12 | Cận biên | request.path: '/orga' (thiếu '/') | user đã đăng nhập, có event | orga_events(request) với request.path='/orga' | Trả về {} – không coi là trang orga | Đúng như kết quả mong đợi | Pass |
