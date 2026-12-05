# U266 · `check_admin_email` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/checks.py` (dòng 103–115)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U266_check_admin_email.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U266-BB-02 | Biên | app_configs: P1; settings.ADMINS (số phần tử): P1 / min (0) | settings.ADMINS=[] | app_configs=None | Trả về list 1 CheckMessage level=INFO, id='pretalx.I002' | Đúng như kết quả mong đợi | Pass |
| U266-BB-03 | Cận biên | app_configs: P1; settings.ADMINS (số phần tử): P2 / min+1 (1) | settings.ADMINS=[('Admin','admin@example.org')] | app_configs=None | Trả về [] | Đúng như kết quả mong đợi | Pass |
| U266-BB-04 | Cận biên | settings.ADMINS (số phần tử): P2 / min+2 (2) | settings.ADMINS có 2 phần tử | app_configs=[] | Trả về [] (app_configs=[] falsy vẫn kiểm tra) | Đúng như kết quả mong đợi | Pass |
