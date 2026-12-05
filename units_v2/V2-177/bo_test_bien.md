# V2-177 · `DashboardEventListView.get_context_data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 78–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_177_DashboardEventListView_get_context_data.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-177-BB-05 | Biên | `event.date_to == today` (`2026-06-15`) | `now().date() == 2026-06-15` | `self.queryset=[e(2026-06-15)]` | `current_orga_events=[e]`, `past_orga_events=[]` | Đúng như kết quả mong đợi | Pass |
| V2-177-BB-06 | Cận biên | `event.date_to == today - 1 ngày` (`2026-06-14`) | `now().date() == 2026-06-15` | `self.queryset=[e(2026-06-14)]` | `current_orga_events=[]`, `past_orga_events=[e]` | Đúng như kết quả mong đợi | Pass |
| V2-177-BB-07 | Cận biên | `event.date_to == today + 1 ngày` (`2026-06-16`) | `now().date() == 2026-06-15` | `self.queryset=[e(2026-06-16)]` | `current_orga_events=[e]`, `past_orga_events=[]` | Đúng như kết quả mong đợi | Pass |
| V2-177-BB-08 | Biên | `len(self.queryset) == 0` (min=0) | `now().date() == 2026-06-15` | `self.queryset=[]` | `current_orga_events=[]`, `past_orga_events=[]` | Đúng như kết quả mong đợi | Pass |
| V2-177-BB-09 | Cận biên | `len(self.queryset) == 2` (min+2, 2 sự kiện current) | `now().date() == 2026-06-15` | `self.queryset=[e1(2026-06-15), e2(2026-06-16)]` | `current_orga_events=[e2, e1]`, `past_orga_events=[]` | Đúng như kết quả mong đợi | Pass |
