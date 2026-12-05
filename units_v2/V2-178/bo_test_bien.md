# V2-178 · `EventDashboardView.get_plugin_tiles` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 299–306)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_178_EventDashboardView_get_plugin_tiles.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-178-BB-05 | Biên | số receiver = 0 (min=0) | `self.request.event = ev` | `send_robust` trả về `[]` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-178-BB-06 | Cận biên | số receiver = 1 (`min+1`), response là `list` rỗng (len=0) | `self.request.event = ev` | `send_robust` trả về `[("r1", [])]` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-178-BB-07 | Cận biên | số receiver = 1 (`min+1`), response là `list` 1 phần tử (len=1) | `self.request.event = ev` | `send_robust` trả về `[("r1", [{"t": 1}])]` | Trả về `[{"t": 1}]` | Đúng như kết quả mong đợi | Pass |
| V2-178-BB-08 | Cận biên | số receiver = 2 (`min+2`) | `self.request.event = ev` | `send_robust` trả về `[("r1", {"t": 1}), ("r2", [{"t": 2}])]` | Trả về `[{"t": 1}, {"t": 2}]` | Đúng như kết quả mong đợi | Pass |
