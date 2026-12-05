# U350 · `BaseEventExtraLinkFormSet.save_new` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 429–434)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U350_BaseEventExtraLinkFormSet_save_new.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U350-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L432→L433 (Đúng); L432→L434 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U350-WB-01 | P1 | Kịch bản dựng trong test: base event extra link formset save new sets role and respects commit | assert inst_committed.role == "footer"; assert inst_uncommitted.role == "footer"; assert saved_instances == [inst_committed] | L432→L433 (Đúng); L432→L434 (Sai) | Pass |
