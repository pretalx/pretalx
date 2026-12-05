# U191 · `create_speaker_profile` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/domain/profile.py` (dòng 21–41)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U191_create_speaker_profile.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U191-WB-01 | `START → 1 → 2 → EXIT` | L25→L26 (Đúng) |
| P2 | U191-WB-02 | `START → 1 → 3 → EXIT` | L25→L27 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U191-WB-01 | P1 | Kịch bản dựng trong test: requires email or name | ném ValueError | L25→L26 (Đúng) | Pass |
| U191-WB-02 | P2 | Kịch bản dựng trong test: saves and logs | assert result is created[0]; assert result.saved is True; assert result.kwargs == { "event": event, "name": "Ada Lovelace", "email": "ada@example.com", "locale": "en", "origin": SpeakerProfileOrigin.ORGA, }; … (+1 assert) | L25→L27 (Sai) | Pass |
