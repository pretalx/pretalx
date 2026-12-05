# U004 · `build_widget_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/interfaces/widget.py` (dòng 9–145)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U004_build_widget_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 24`, `E = 33`, `V(G) = 11`, `C2 = 20/20 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U004-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 8 → 9 → 8 → 22 → 9 → 10 → 9 → 11 → 12 → 11 → 21 → 12 → 13 → 12 → 14 → 15 → 16 → 17 → 18 → 19 → EXIT` | L19→L20 (Đúng); L21→L22 (Đúng); L35→L36 (Đúng); L52→L53 (lặp); L52→L98 (thoát vòng lặp); L53→L54 (Đúng); L53→L55 (Sai); L55→L56 (Đúng); L55→L88 (Sai); L56→L57 (Đúng); L56→L58 (Sai); L80→L81 (Đúng); L82→L83 (Đúng); L84→L85 (Đúng) |
| P2 | U004-WB-02 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 8 → 22 → 9 → 11 → 12 → 14 → 16 → 18 → 20 → EXIT` | L19→L21 (Sai); L21→L23 (Sai); L35→L37 (Sai); L52→L53 (lặp); L52→L98 (thoát vòng lặp); L53→L55 (Sai); L55→L56 (Đúng); L56→L58 (Sai); L80→L82 (Sai); L82→L84 (Sai); L84→L86 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U004-WB-01 | P1 | Kịch bản dựng trong test: full branches | assert len(annotated) == 1; assert ("all",) in schedule.talks.calls; assert ("exclude", {"slot_type": SlotType.BLOCKER}) in schedule.talks.calls; … (+16 assert) | L19→L20 (Đúng); L21→L22 (Đúng); L35→L36 (Đúng); L52→L53 (lặp); L52→L98 (thoát vòng lặp); L53→L54 (Đúng); L53→L55 (Sai); L55→L56 (Đúng); L55→L88 (Sai); L56→L57 (Đúng); L56→L58 (Sai); L80→L81 (Đúng); L82→L83 (Đúng); L84→L85 (Đúng) | Pass |
| U004-WB-02 | P2 | Kịch bản dựng trong test: defaults and no avatar | assert ("filter", {"is_visible": True}) in schedule.talks.calls; assert not any(c[0] == "exclude" for c in schedule.talks.calls); assert len(result["talks"]) == 1; … (+7 assert) | L19→L21 (Sai); L21→L23 (Sai); L35→L37 (Sai); L52→L53 (lặp); L52→L98 (thoát vòng lặp); L53→L55 (Sai); L55→L56 (Đúng); L56→L58 (Sai); L80→L82 (Sai); L82→L84 (Sai); L84→L86 (Sai) | Pass |
