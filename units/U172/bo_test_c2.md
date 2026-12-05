# U172 · `TalkList.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/schedule.py` (dòng 311–338)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U172_TalkList_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U172-WB-01 | `START → 1 → 2 → 3 → 5 → EXIT` | L322→L323 (Đúng); L324→L326 (Sai) |
| P2 | U172-WB-02 | `START → 1 → 3 → 4 → EXIT` | L322→L324 (Sai); L324→L325 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U172-WB-01 | P1 | Kịch bản dựng trong test: talk list post creates slot with dict room and explicit times | assert response.status_code == 200; assert json.loads(response.content) == {"id": 55}; assert rooms_query.filter_kwargs == {"pk": 7}; … (+3 assert) | L322→L323 (Đúng); L324→L326 (Sai) | Pass |
| U172-WB-02 | P2 | payload={'room': None} | assert response.status_code == 400; assert json.loads(response.content) == {"error": "Room unavailable."} | L322→L324 (Sai); L324→L325 (Đúng) | Pass |
