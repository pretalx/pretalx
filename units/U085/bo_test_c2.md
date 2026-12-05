# U085 · `widget_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/widget.py` (dòng 85–127)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U085_widget_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 20`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U085-WB-01 | `START → 1 → 3 → 5 → 9 → 10 → 11 → 12 → EXIT` | L102→L107 (Sai); L107→L110 (Sai); L112→L116 (Sai); L116→L117 (Đúng); L120→L121 (Đúng) |
| P2 | U085-WB-02 | `START → 1 → 3 → 5 → 6 → 8 → 11 → 13 → EXIT` | L102→L107 (Sai); L107→L110 (Sai); L112→L113 (Đúng); L113→L115 (Sai); L120→L123 (Sai) |
| P3 | U085-WB-03 | `START → 1 → 2 → EXIT` | L102→L103 (Đúng) |
| P4 | U085-WB-04 | `START → 1 → 3 → 4 → EXIT` | L102→L107 (Sai); L107→L108 (Đúng) |
| P5 | U085-WB-05 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L102→L107 (Sai); L107→L110 (Sai); L112→L113 (Đúng); L113→L114 (Đúng) |
| P6 | U085-WB-06 | `START → 1 → 3 → 5 → 9 → 11 → 13 → EXIT` | L102→L107 (Sai); L107→L110 (Sai); L112→L116 (Sai); L116→L119 (Sai); L120→L123 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U085-WB-01 | P1 | Kịch bản dựng trong test: raises 404 when no schedule found | ném Http404 | L102→L107 (Sai); L107→L110 (Sai); L112→L116 (Sai); L116→L117 (Đúng); L120→L121 (Đúng) | Pass |
| U085-WB-02 | P2 | Kịch bản dựng trong test: wip uses wip schedule and all talks | assert response.status_code == 200; assert json.loads(response.content) == {"talks": ["a"]}; assert response["Access-Control-Allow-Origin"] == "*"; … (+2 assert) | L102→L107 (Sai); L107→L110 (Sai); L112→L113 (Đúng); L113→L115 (Sai); L120→L123 (Sai) | Pass |
| U085-WB-03 | P3 | Kịch bản dựng trong test: options returns cors preflight | assert response.status_code == 200; assert json.loads(response.content) == {}; assert response["Access-Control-Allow-Origin"] == "*"; … (+1 assert) | L102→L103 (Đúng) | Pass |
| U085-WB-04 | P4 | Kịch bản dựng trong test: raises 404 without widget permission | ném Http404 | L102→L107 (Sai); L107→L108 (Đúng) | Pass |
| U085-WB-05 | P5 | Kịch bản dựng trong test: wip raises 404 without orga permission | ném Http404 | L102→L107 (Sai); L107→L110 (Sai); L112→L113 (Đúng); L113→L114 (Đúng) | Pass |
| U085-WB-06 | P6 | Kịch bản dựng trong test: without version falls back to current schedule | assert response.status_code == 200; assert calls == [(current_schedule, False)] | L102→L107 (Sai); L107→L110 (Sai); L112→L116 (Sai); L116→L119 (Sai); L120→L123 (Sai) | Pass |
