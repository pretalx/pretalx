# U144 · `TalkUpdate.patch` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/schedule.py` (dòng 385–415)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U144_TalkUpdate_patch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U144-WB-01 | `START → 1 → 2 → 4 → 5 → 7 → EXIT` | L388→L389 (Đúng); L391→L393 (Sai); L400→L401 (Đúng); L402→L405 (Sai) |
| P2 | U144-WB-02 | `START → 1 → 2 → 4 → 5 → 6 → EXIT` | L388→L389 (Đúng); L391→L393 (Sai); L400→L401 (Đúng); L402→L403 (Đúng) |
| P3 | U144-WB-03 | `START → 1 → 2 → 4 → 7 → EXIT` | L388→L389 (Đúng); L391→L393 (Sai); L400→L405 (Sai) |
| P4 | U144-WB-04 | `START → 1 → 2 → 3 → EXIT` | L388→L389 (Đúng); L391→L392 (Đúng) |
| P5 | U144-WB-05 | `START → 1 → 8 → EXIT` | L388→L407 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U144-WB-01 | P1 | Kịch bản dựng trong test: talk update patch moves break skips empty description | assert response.status_code == 200; assert talk.description == "Keep"; assert saved == [] | L388→L389 (Đúng); L391→L393 (Sai); L400→L401 (Đúng); L402→L405 (Sai) | Pass |
| U144-WB-02 | P2 | Kịch bản dựng trong test: talk update patch moves break updates nonempty description | assert response.status_code == 200; assert len(moved) == 1; assert str(talk.description) == "Lunch"; … (+2 assert) | L388→L389 (Đúng); L391→L393 (Sai); L400→L401 (Đúng); L402→L403 (Đúng) | Pass |
| U144-WB-03 | P3 | Kịch bản dựng trong test: talk update patch moves submission without touching description | assert response.status_code == 200; assert json.loads(response.content) == {"id": 3} | L388→L389 (Đúng); L391→L393 (Sai); L400→L405 (Sai) | Pass |
| U144-WB-04 | P4 | Kịch bản dựng trong test: talk update patch returns 400 when room missing | assert response.status_code == 400; assert json.loads(response.content) == {"error": "Room unavailable."} | L388→L389 (Đúng); L391→L392 (Đúng) | Pass |
| U144-WB-05 | P5 | Kịch bản dựng trong test: talk update patch unschedules when start missing | assert response.status_code == 200; assert unscheduled == [talk] | L388→L407 (Sai) | Pass |
