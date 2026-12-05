# U297 · `SubmissionSpeakersReorder.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 421–431)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U297_SubmissionSpeakersReorder_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U297-WB-01 | `START → 1 → 2 → EXIT` | L423→L424 (Đúng) |
| P2 | U297-WB-02 | `START → 1 → 3 → EXIT` | L423→L425 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U297-WB-01 | P1 | Kịch bản dựng trong test: submission speakers reorder post empty order | assert response.status_code == 400 | L423→L424 (Đúng) | Pass |
| U297-WB-02 | P2 | Kịch bản dựng trong test: submission speakers reorder post success | assert response.status_code == 204; assert calls == [ ( view.object, {"role_ids": ["2", "1"], "person": request.user, "orga": True}, ) ] | L423→L425 (Sai) | Pass |
