# U320 · `SpeakerViewSet.get_serializer_context` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/speaker.py` (dòng 117–130)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U320_SpeakerViewSet_get_serializer_context.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U320-WB-01 | `START → 1 → 3 → EXIT` | L119→L121 (Sai) |
| P2 | U320-WB-02 | `START → 1 → 2 → EXIT` | L119→L120 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U320-WB-01 | P1 | is_orga=False | assert result == { "base": True, "questions": ["q1"], "submissions": ["sub1"], "public_tags": not is_orga, "public_resources": not is_orga, } | L119→L121 (Sai) | Pass |
| U320-WB-02 | P2 | Kịch bản dựng trong test: speaker get serializer context without event | assert view.get_serializer_context() == {"base": True} | L119→L120 (Đúng) | Pass |
