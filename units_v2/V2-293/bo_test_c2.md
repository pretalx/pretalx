# V2-293 · `BaseEventExtraLinkFormSet.save_new` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 429–434)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_293_BaseEventExtraLinkFormSet_save_new.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-293-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L432→L433 (Đúng); L432→L434 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-293-WB-01 | P1 | `test_base_event_extra_link_formset_save_new_sets_role_and_respects_commit` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_293_BaseEventExtraLinkFormSet_save_new.py` | L432→L433 (Đúng); L432→L434 (Sai) | Pass |
