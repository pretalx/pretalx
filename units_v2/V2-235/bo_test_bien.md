# V2-235 · `check_postgres_version_deploy` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/checks.py` (dòng 219–222)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_235_check_postgres_version_deploy.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-235-BVA-01 | Biên | `len(app_configs) = 0` (`[]`) | `_postgres_version_messages()` trả về `["W007"]` | `check_postgres_version_deploy([])` | Trả về `["W007"]` | Đúng như kết quả mong đợi | Pass |
| V2-235-BVA-02 | Cận biên | `len(app_configs) = 1` (`[cfg1]`) | `_postgres_version_messages()` trả về `["W007"]` | `check_postgres_version_deploy(["cfg1"])` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
