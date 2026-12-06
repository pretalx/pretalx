# V2-293 · `BaseEventExtraLinkFormSet.save_new` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 429–434)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_293_BaseEventExtraLinkFormSet_save_new.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-293-WB-01 | `START → 1 → 2 → 3 → EXIT ; START → 1 → 3 → EXIT` | L432→L433 (Đúng); L432→L434 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-293-WB-01 | P1 | `test_base_event_extra_link_formset_save_new_sets_role_and_respects_commit` | saved_instances = []; formset = event_forms.BaseEventExtraLinkFormSet.__new__(event_forms.BaseEventExtraLinkFor…; formset.role = 'footer' (+2 thiết lập) | assert inst_committed.role == 'footer'; assert inst_uncommitted.role == 'footer'; assert saved_instances == [inst_committed] | L432→L433 (Đúng); L432→L434 (Sai) | Pass |
