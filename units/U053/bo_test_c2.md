# U053 · `EventDashboardView.get_attention_items` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 205–297)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U053_EventDashboardView_get_attention_items.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 18`, `E = 25`, `V(G) = 9`, `C2 = 16/16 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U053-WB-01 | `START → 1 → 2 → 3 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 13 → 14 → 15 → EXIT` | L208→L209 (Đúng); L215→L226 (Sai); L226→L227 (Đúng); L237→L238 (Đúng); L250→L251 (Đúng); L268→L269 (Đúng); L282→L283 (Đúng); L284→L285 (Đúng) |
| P2 | U053-WB-02 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 13 → 14 → 16 → EXIT` | L208→L210 (Sai); L215→L226 (Sai); L226→L237 (Sai); L237→L250 (Sai); L250→L268 (Sai); L268→L282 (Sai); L282→L283 (Đúng); L284→L297 (Sai) |
| P3 | U053-WB-03 | `START → 1 → 2 → 3 → 4 → 7 → 8 → 9 → 10 → 11 → 12 → 13 → 14 → 15 → EXIT` | L208→L209 (Đúng); L215→L216 (Đúng); L237→L238 (Đúng); L250→L251 (Đúng); L268→L269 (Đúng); L282→L283 (Đúng); L284→L285 (Đúng) |
| P4 | U053-WB-04 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 13 → 16 → EXIT` | L208→L210 (Sai); L215→L226 (Sai); L226→L237 (Sai); L237→L250 (Sai); L250→L268 (Sai); L268→L282 (Sai); L282→L297 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U053-WB-01 | P1 | blocker='type' | expected_url_suffix='/cfp/types/' ¦ assert items[0] == {"type": "live"}; assert items[1]["url"] == expected_url_suffix; assert items[2]["count"] == 2; … (+3 assert) | L208→L209 (Đúng); L215→L226 (Sai); L226→L227 (Đúng); L237→L238 (Đúng); L250→L251 (Đúng); L268→L269 (Đúng); L282→L283 (Đúng); L284→L285 (Đúng) | Pass |
| U053-WB-02 | P2 | Kịch bản dựng trong test: empty when all clear | assert items == [] | L208→L210 (Sai); L215→L226 (Sai); L226→L237 (Sai); L237→L250 (Sai); L250→L268 (Sai); L268→L282 (Sai); L282→L283 (Đúng); L284→L297 (Sai) | Pass |
| U053-WB-03 | P3 | blocker='track' | expected_url_suffix='/cfp/tracks/' ¦ assert items[0] == {"type": "live"}; assert items[1]["url"] == expected_url_suffix; assert items[2]["count"] == 2; … (+3 assert) | L208→L209 (Đúng); L215→L216 (Đúng); L237→L238 (Đúng); L250→L251 (Đúng); L268→L269 (Đúng); L282→L283 (Đúng); L284→L285 (Đúng) | Pass |
| U053-WB-04 | P4 | Kịch bản dựng trong test: skips outbox without permission | assert items == [] | L208→L210 (Sai); L215→L226 (Sai); L226→L237 (Sai); L237→L250 (Sai); L250→L268 (Sai); L268→L282 (Sai); L282→L297 (Sai) | Pass |
