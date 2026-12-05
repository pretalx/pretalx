# U359 · `AddSpeakerForm._render_invite` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 135–154)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U359_AddSpeakerForm__render_invite.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U359-WB-01 | `START → 1 → 3 → EXIT` | L137→L139 (Sai) |
| P2 | U359-WB-02 | `START → 1 → 2 → EXIT` | L137→L138 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U359-WB-01 | P1 | with_submission=False | assert rendered == {"subject": "Hi Ada", "text": "Body Ada"}; assert ("submission" in captured["kwargs"]) is with_submission | L137→L139 (Sai) | Pass |
| U359-WB-02 | P2 | with_submission=True | assert rendered == {"subject": "Hi Ada", "text": "Body Ada"}; assert ("submission" in captured["kwargs"]) is with_submission | L137→L138 (Đúng) | Pass |
