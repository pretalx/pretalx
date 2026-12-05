# U022 · `resolve_log_changes` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/log.py` (dòng 193–251)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U022_resolve_log_changes.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 32`, `E = 45`, `V(G) = 15`, `C2 = 28/28 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U022-WB-01 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 8 → 30 → 9 → 10 → 9 → 11 → 12 → 11 → 16 → 12 → 13 → 12 → 14 → 15 → 14 → 29 → 16 → 17 → 16 → 19 → 17 → 18 → 17 → 29 → 19 → 20 → 19 → 21 → 22 → 21 → 23 → 24 → 25 → 24 → 26 → 27 → 26 → 29 → EXIT` | L194→L196 (Sai); L197→L199 (Sai); L200→L202 (Sai); L203→L204 (lặp); L203→L251 (thoát vòng lặp); L205→L206 (Đúng); L205→L207 (Sai); L207→L208 (Đúng); L207→L215 (Sai); L209→L210 (Đúng); L209→L212 (Sai); L212→L213 (Đúng); L212→L250 (Sai); L215→L216 (Đúng); L215→L223 (Sai); L218→L219 (Đúng); L218→L250 (Sai); L223→L224 (Đúng); L223→L226 (Sai); L229→L230 (Đúng); L229→L232 (Sai); L234→L235 (khớp); L234→L241 (không khớp); L241→L242 (khớp); L241→L250 (không khớp) |
| P2 | U022-WB-02 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → 6 → EXIT` | L194→L195 (Đúng); L194→L196 (Sai); L197→L198 (Đúng); L197→L199 (Sai); L200→L201 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U022-WB-01 | P1 | Kịch bản dựng trong test: covers all key and field branches | assert "ignored" not in result; assert result["question-1"]["question"] is question_obj; assert result["question-1"]["label"] == "What is your role?"; … (+13 assert) | L194→L196 (Sai); L197→L199 (Sai); L200→L202 (Sai); L203→L204 (lặp); L203→L251 (thoát vòng lặp); L205→L206 (Đúng); L205→L207 (Sai); L207→L208 (Đúng); L207→L215 (Sai); L209→L210 (Đúng); L209→L212 (Sai); L212→L213 (Đúng); L212→L250 (Sai); L215→L216 (Đúng); L215→L223 (Sai); L218→L219 (Đúng); L218→L250 (Sai); L223→L224 (Đúng); L223→L226 (Sai); L229→L230 (Đúng); L229→L232 (Sai); L234→L235 (khớp); L234→L241 (không khớp); L241→L242 (khớp); L241→L250 (không khớp) | Pass |
| U022-WB-02 | P2 | Kịch bản dựng trong test: returns none for missing data changes or object | assert log_mod.resolve_log_changes(SimpleNamespace(data=None)) is None; assert log_mod.resolve_log_changes(SimpleNamespace(data={"changes": {}})) is None; assert ( log_mod.resolve_log_changes( SimpleNamespace(data={"changes": {"a": {"old": 1}}}, content_object=None) ) is None ) | L194→L195 (Đúng); L194→L196 (Sai); L197→L198 (Đúng); L197→L199 (Sai); L200→L201 (Đúng) | Pass |
