# U107 · `PreferencesView.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/person.py` (dòng 185–235)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U107_PreferencesView_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 19`, `E = 25`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U107-WB-01 | `START → 1 → 3 → 5 → 9 → 10 → 9 → 15 → 10 → 12 → 14 → EXIT` | L191→L194 (Sai); L196→L200 (Sai); L203→L212 (Sai); L212→L213 (Đúng); L212→L224 (Sai); L213→L217 (Sai); L217→L222 (Sai) |
| P2 | U107-WB-02 | `START → 1 → 3 → 5 → 6 → 8 → 9 → 10 → 12 → 13 → EXIT` | L191→L194 (Sai); L196→L200 (Sai); L203→L204 (Đúng); L204→L208 (Sai); L212→L213 (Đúng); L213→L217 (Sai); L217→L218 (Đúng) |
| P3 | U107-WB-03 | `START → 1 → 3 → 5 → 6 → 5 → 9 → 6 → 7 → 9 → 10 → 11 → EXIT` | L191→L194 (Sai); L196→L200 (Sai); L203→L204 (Đúng); L203→L212 (Sai); L204→L205 (Đúng); L212→L213 (Đúng); L213→L214 (Đúng) |
| P4 | U107-WB-04 | `START → 1 → 2 → EXIT` | L191→L192 (Đúng) |
| P5 | U107-WB-05 | `START → 1 → 3 → 4 → EXIT` | L191→L194 (Sai); L196→L197 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U107-WB-01 | P1 | Kịch bản dựng trong test: preferences view post clears empty ordering or skips none | assert resp1.status_code == 200; assert prefs1.ops == [("clear", "tables.t.ordering", False), ("save",)]; assert resp2.status_code == 200; … (+1 assert) | L191→L194 (Sai); L196→L200 (Sai); L203→L212 (Sai); L212→L213 (Đúng); L212→L224 (Sai); L213→L217 (Sai); L217→L222 (Sai) | Pass |
| U107-WB-02 | P2 | Kịch bản dựng trong test: preferences view post sets columns and ordering | assert resp.status_code == 200; assert prefs.ops == [ ("set", "tables.t.columns", ["a", "b"], False), ("set", "tables.t.ordering", ["-date"], False), ("save",), ] | L191→L194 (Sai); L196→L200 (Sai); L203→L204 (Đúng); L204→L208 (Sai); L212→L213 (Đúng); L213→L217 (Sai); L217→L218 (Đúng) | Pass |
| U107-WB-03 | P3 | Kịch bản dựng trong test: preferences view post validates columns and ordering types | assert resp1.status_code == 400; assert json.loads(resp1.content) == {"error": "columns must be a list"}; assert resp2.status_code == 400; … (+1 assert) | L191→L194 (Sai); L196→L200 (Sai); L203→L204 (Đúng); L203→L212 (Sai); L204→L205 (Đúng); L212→L213 (Đúng); L213→L214 (Đúng) | Pass |
| U107-WB-04 | P4 | Kịch bản dựng trong test: preferences view post requires table name | assert resp.status_code == 400; assert json.loads(resp.content) == {"error": "table_name is required"} | L191→L192 (Đúng) | Pass |
| U107-WB-05 | P5 | Kịch bản dựng trong test: preferences view post reset | assert resp.status_code == 200; assert json.loads(resp.content) == {"success": True}; assert prefs.ops == [ ("clear", "tables.submissions.columns", False), ("clear", "tables.submissions.ordering", True), ] | L191→L194 (Sai); L196→L197 (Đúng) | Pass |
