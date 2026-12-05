# U168 · `AddSpeakerForm._resolve_speaker` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 241–257)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U168_AddSpeakerForm__resolve_speaker.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U168-WB-01 | `START → 1 → 3 → 5 → EXIT` | L244→L246 (Sai); L246→L250 (Sai) |
| P2 | U168-WB-02 | `START → 1 → 3 → 4 → EXIT` | L244→L246 (Sai); L246→L249 (Đúng) |
| P3 | U168-WB-03 | `START → 1 → 2 → EXIT` | L244→L245 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U168-WB-01 | P1 | Kịch bản dựng trong test: add speaker form resolve speaker creates new profile | assert result is created; assert form.created_profile is True; assert captured["event"] is form.event; … (+1 assert) | L244→L246 (Sai); L246→L250 (Sai) | Pass |
| U168-WB-02 | P2 | Kịch bản dựng trong test: add speaker form resolve speaker returns existing by email | assert form._resolve_speaker(user=None) is existing | L244→L246 (Sai); L246→L249 (Đúng) | Pass |
| U168-WB-03 | P3 | Kịch bản dựng trong test: add speaker form resolve speaker returns selected profile | assert form._resolve_speaker(user=None) is profile | L244→L245 (Đúng) | Pass |
