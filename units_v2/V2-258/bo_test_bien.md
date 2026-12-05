# V2-258 · `ActionsColumn.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 270–278)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_258_ActionsColumn___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-258-BB-05 | Biên | `len(actions) = 0` (biên dưới vòng lặp) | `ActionsColumn` mặc định | `ActionsColumn(actions={})` | `col.actions == {}` và `col.orderable is False` | Đúng như kết quả mong đợi | Pass |
| V2-258-BB-06 | Cận biên | `len(actions) = 1` (cận biên dưới, 1 khóa) | `ActionsColumn` mặc định | `ActionsColumn(actions={"send": {"url": "urls.mail"}})` | `len(col.actions) == 1`, `col.actions["send"]["url"] == "urls.mail"`, giữ nguyên `icon="envelope"` từ `default_actions` | Đúng như kết quả mong đợi | Pass |
| V2-258-BB-07 | Cận biên | `len(actions) = 2` (vòng lặp 2 phần tử) | `ActionsColumn` mặc định | `ActionsColumn(actions={"copy": {"color": "primary"}, "custom": {"icon": "star"}})` | `len(col.actions) == 2`, có cả khóa `"copy"` đã gộp và khóa `"custom"` mới | Đúng như kết quả mong đợi | Pass |
