# U120 · `Event.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/models/event.py` (dòng 465–481)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U120_Event_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 10`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U120-WB-01 | `START → 1 → 2 → 1 → 3 → 5 → EXIT` | L467→L468 (Đúng); L467→L469 (Sai); L472→L474 (Sai); L474→thoát hàm (Sai) |
| P2 | U120-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L467→L468 (Đúng); L472→L473 (Đúng) |
| P3 | U120-WB-03 | `START → 1 → 2 → 3 → 5 → 6 → EXIT` | L467→L468 (Đúng); L472→L474 (Sai); L474→L475 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U120-WB-01 | P1 | Kịch bản dựng trong test: normalises slug and validates uniqueness | assert ev_new.slug == "myevent"; assert calls[0] == ("myevent", None); assert ev_existing.slug == ""; … (+1 assert) | L467→L468 (Đúng); L467→L469 (Sai); L472→L474 (Sai); L474→thoát hàm (Sai) | Pass |
| U120-WB-02 | P2 | Kịch bản dựng trong test: rejects date from after date to | assert "date_from" in exc_info.value.message_dict; ném ValidationError | L467→L468 (Đúng); L472→L473 (Đúng) | Pass |
| U120-WB-03 | P3 | Kịch bản dựng trong test: rejects locale not in locales | assert "locale" in exc_info.value.message_dict; ném ValidationError | L467→L468 (Đúng); L472→L474 (Sai); L474→L475 (Đúng) | Pass |
