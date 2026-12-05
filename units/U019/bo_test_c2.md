# U019 · `merge_speaker_profiles` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/domain/profile.py` (dòng 172–244)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U019_merge_speaker_profiles.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 35`, `E = 48`, `V(G) = 15`, `C2 = 28/28 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U019-WB-01 | `START → 2 → 3 → 2 → 5 → 3 → 2 → 3 → 4 → 5 → 6 → 7 → 9 → 10 → 11 → 12 → 13 → 14 → 15 → 16 → 19 → 20 → 19 → 25 → 20 → 21 → 20 → 24 → 21 → 22 → 21 → 23 → 26 → 27 → 26 → 30 → 27 → 28 → 27 → 29 → 31 → 32 → 31 → 33 → EXIT` | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L176→L177 (Đúng); L179→L180 (Đúng); L181→L182 (Đúng); L187→L188 (Đúng); L192→L193 (Đúng); L198→L200 (Đúng); L202→L203 (Đúng); L212→L213 (lặp); L212→L223 (thoát vòng lặp); L215→L216 (Đúng); L215→L221 (Sai); L216→L217 (Đúng); L216→L218 (Sai); L228→L229 (lặp); L228→L235 (thoát vòng lặp); L229→L230 (Đúng); L229→L232 (Sai); L237→L238 (lặp); L237→L241 (thoát vòng lặp) |
| P2 | U019-WB-02 | `START → 2 → 3 → 2 → 5 → 3 → 2 → 5 → 6 → 8 → 9 → 11 → 13 → 15 → 17 → 19 → 20 → 19 → 25 → 20 → 21 → 23 → 26 → 30 → 31 → 33 → EXIT` | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L179→L180 (Đúng); L181→L186 (Sai); L187→L191 (Sai); L192→L198 (Sai); L198→L202 (Sai); L202→L206 (Sai); L212→L213 (lặp); L212→L223 (thoát vòng lặp); L215→L216 (Đúng); L216→L218 (Sai); L228→L235 (thoát vòng lặp); L237→L241 (thoát vòng lặp) |
| P3 | U019-WB-03 | `START → 2 → 3 → 2 → 5 → 3 → 2 → 5 → 9 → 11 → 13 → 14 → 15 → 17 → 19 → 25 → 26 → 30 → 31 → 33 → EXIT` | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L179→L187 (Sai); L187→L191 (Sai); L192→L198 (Sai); L198→L200 (Đúng); L202→L206 (Sai); L212→L223 (thoát vòng lặp); L228→L235 (thoát vòng lặp); L237→L241 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U019-WB-01 | P1 | Kịch bản dựng trong test: merges fields picture availability answers roles and mails | assert result is survivor; assert survivor.name == "Merged Name"; assert survivor.biography == "Survivor Bio"; … (+26 assert) | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L176→L177 (Đúng); L179→L180 (Đúng); L181→L182 (Đúng); L187→L188 (Đúng); L192→L193 (Đúng); L198→L200 (Đúng); L202→L203 (Đúng); L212→L213 (lặp); L212→L223 (thoát vòng lặp); L215→L216 (Đúng); L215→L221 (Sai); L216→L217 (Đúng); L216→L218 (Sai); L228→L229 (lặp); L228→L235 (thoát vòng lặp); L229→L230 (Đúng); L229→L232 (Sai); L237→L238 (lặp); L237→L241 (thoát vòng lặp) | Pass |
| U019-WB-02 | P2 | Kịch bản dựng trong test: handles survivor defaults and empty relations | assert survivor.internal_notes == "Only merged note"; assert survivor.has_arrived is False; assert merged.availabilities.deleted is True; … (+2 assert) | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L179→L180 (Đúng); L181→L186 (Sai); L187→L191 (Sai); L192→L198 (Sai); L198→L202 (Sai); L202→L206 (Sai); L212→L213 (lặp); L212→L223 (thoát vòng lặp); L215→L216 (Đúng); L216→L218 (Sai); L228→L235 (thoát vòng lặp); L237→L241 (thoát vòng lặp) | Pass |
| U019-WB-03 | P3 | Kịch bản dựng trong test: without notes or merged picture | assert survivor.internal_notes == ""; assert merged_pic.saved_fields == [["updated"]]; assert "has_arrived_merged" not in survivor.logged[0][1]["data"]; … (+1 assert) | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L179→L187 (Sai); L187→L191 (Sai); L192→L198 (Sai); L198→L200 (Đúng); L202→L206 (Sai); L212→L223 (thoát vòng lặp); L228→L235 (thoát vòng lặp); L237→L241 (thoát vòng lặp) | Pass |
