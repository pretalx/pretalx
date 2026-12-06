# V2-111 · `Event.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/models/event.py` (dòng 465–481)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_111_Event_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 10`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-111-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 6 → EXIT` | L467→L468 (Đúng); L467→L469 (Sai); L472→L474 (Sai); L474→thoát hàm (Sai) |
| P2 | V2-111-WB-02 | `START → 1 → 2 → 4 → 5 → EXIT` | L467→L468 (Đúng); L472→L473 (Đúng) |
| P3 | V2-111-WB-03 | `START → 1 → 2 → 4 → 6 → 7 → EXIT` | L467→L468 (Đúng); L472→L474 (Sai); L474→L475 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-111-WB-01 | P1 | `test_event_clean_normalises_slug_and_validates_uniqueness` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_111_Event_clean.py` | L467→L468 (Đúng); L467→L469 (Sai); L472→L474 (Sai); L474→thoát hàm (Sai) | Pass |
| V2-111-WB-02 | P2 | `test_event_clean_rejects_date_from_after_date_to` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_111_Event_clean.py` | L467→L468 (Đúng); L472→L473 (Đúng) | Pass |
| V2-111-WB-03 | P3 | `test_event_clean_rejects_locale_not_in_locales` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_111_Event_clean.py` | L467→L468 (Đúng); L472→L474 (Sai); L474→L475 (Đúng) | Pass |
