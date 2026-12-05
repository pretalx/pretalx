# V2-236 · `url_info` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/context_processors.py` (dòng 25–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_236_url_info.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-236-BVA-01 | Biên | `len(namespaces) = 0` (`[]`) | `user.is_anonymous=False` | `url_info(request)` | `{}` | Đúng như kết quả mong đợi | Pass |
| V2-236-BVA-02 | Cận biên | `len(namespaces ∩ {"orga","plugins"}) = 1` (`["orga"]`) | `user.is_anonymous=False`, `resolve` trả `"dashboard"` | `url_info(request)` | `{"url_name": "dashboard"}` | Đúng như kết quả mong đợi | Pass |
| V2-236-BVA-03 | Cận biên | `len(namespaces ∩ {"orga","plugins"}) = 2` (`["orga", "plugins"]`) | `user.is_anonymous=False`, `resolve` trả `"plugin.settings"` | `url_info(request)` | `{"url_name": "plugin.settings"}` | Đúng như kết quả mong đợi | Pass |
