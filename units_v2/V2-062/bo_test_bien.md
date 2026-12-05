# V2-062 · `apply_plugin_changes` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/domain/plugins.py` (dòng 7–23)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_062_apply_plugin_changes.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-062-BB-07 | Biên | len(modules) == 0, cài mới 0, gỡ 0 (plugin_list rỗng) | plugin_list=[], available={p1, p2} | modules=[] | Trả về sớm, không gọi save() | Đúng như kết quả mong đợi | Pass |
| V2-062-BB-08 | Cận biên | len(modules) == 1, cài mới 1 plugin (vòng lặp install 1 lần) | plugin_list=[], available={p1, p2} | modules=['p1'] | Gọi p1.installed(event) 1 lần, lưu 'p1' | Đúng như kết quả mong đợi | Pass |
| V2-062-BB-09 | Cận biên | len(modules) == 2, cài mới 2 plugin (vòng lặp install 2 lần) | plugin_list=[], available={p1, p2} | modules=['p1', 'p2'] | Gọi p1.installed và p2.installed, lưu đủ 2 plugin | Đúng như kết quả mong đợi | Pass |
| V2-062-BB-10 | Cận biên | Gỡ 2 plugin cùng lúc (vòng lặp uninstall 2 lần) | plugin_list=['p1', 'p2'], available={p1, p2} | modules=[] | Gọi p1.uninstalled và p2.uninstalled, event.plugins='' | Đúng như kết quả mong đợi | Pass |
