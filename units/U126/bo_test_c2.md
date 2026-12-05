# U126 · `SpeakerSerializer.get_answers` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/speaker.py` (dòng 67–79)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U126_SpeakerSerializer_get_answers.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U126-WB-01 | `START → 1 → 3 → 5 → EXIT` | L69→L71 (Sai); L77→L79 (Sai) |
| P2 | U126-WB-02 | `START → 1 → 2 → EXIT` | L69→L70 (Đúng) |
| P3 | U126-WB-03 | `START → 1 → 3 → 4 → EXIT` | L69→L71 (Sai); L77→L78 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U126-WB-01 | P1 | Kịch bản dựng trong test: speaker serializer get answers filters sorts and returns pks | assert serializer.get_answers(_speaker_obj(answers)) == [101, 102] | L69→L71 (Sai); L77→L79 (Sai) | Pass |
| U126-WB-02 | P2 | Kịch bản dựng trong test: speaker serializer get answers returns empty without questions | assert serializer.get_answers(_speaker_obj([])) == [] | L69→L70 (Đúng) | Pass |
| U126-WB-03 | P3 | Kịch bản dựng trong test: speaker serializer get answers uses expanded serializer | assert serializer.get_answers(_speaker_obj([answer])) == [{"id": 101}] | L69→L71 (Sai); L77→L78 (Đúng) | Pass |
