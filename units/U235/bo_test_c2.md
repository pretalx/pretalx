# U235 · `task_generate_thumbnails` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tasks.py` (dòng 34–51)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U235_task_generate_thumbnails.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U235-WB-01 | `START → 2 → 4 → 5 → 4 → EXIT` | L42→L44 (Sai); L44→L45 (lặp); L44→thoát hàm (thoát vòng lặp) |
| P2 | U235-WB-02 | `START → 2 → 3 → EXIT` | L42→L43 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U235-WB-01 | P1 | Kịch bản dựng trong test: creates and logs errors | assert created == [(image, "tiny")]; assert "Could not regenerate large thumbnail for /tmp/avatar.png" in caplog.text | L42→L44 (Sai); L44→L45 (lặp); L44→thoát hàm (thoát vòng lặp) | Pass |
| U235-WB-02 | P2 | Kịch bản dựng trong test: returns when no image | assert created == [] | L42→L43 (Đúng) | Pass |
