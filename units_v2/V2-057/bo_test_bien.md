# V2-057 · `EventPluginSignal.send_robust` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/signals.py` (dòng 91–125)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_057_EventPluginSignal_send_robust.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-057-BB-06 | Biên | `get_live_receivers(sender)` có 0 phần tử (`[]`) | `receivers=[object()]`, `app_cache={"a": 1}` | `sender=event` | Trả về `[]` (vòng lặp 0 lần) | Đúng như kết quả mong đợi | Pass |
| V2-057-BB-07 | Cận biên | `get_live_receivers(sender)` có 1 phần tử | 1 receiver active `r1` | `sender=event` | Trả về `[(r1, "v1")]` (vòng lặp 1 lần) | Đúng như kết quả mong đợi | Pass |
| V2-057-BB-08 | Cận biên | `get_live_receivers(sender)` có 2 phần tử | 2 receiver active `r_b`, `r_a` | `sender=event` | Trả về `[(r_a, "va"), (r_b, "vb")]` (vòng lặp 2 lần, đã sort) | Đúng như kết quả mong đợi | Pass |
