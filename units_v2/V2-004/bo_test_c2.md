# V2-004 · `merge_speaker_profiles` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/domain/profile.py` (dòng 172–244)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_004_merge_speaker_profiles.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 35`, `E = 48`, `V(G) = 15`, `C2 = 28/28 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-004-WB-01 | `START → 1 → 2 → 1 → 4 → 2 → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 9 → 10 → 12 → 13 → 14 → 15 → 16 → 17 → 19 → 20 → 19 → 26 → 21 → 22 → 21 → 25 → 22 → 23 → 22 → 24 → 27 → 28 → 27 → 31 → 28 → 29 → 28 → 30 → 32 → 33 → 32 → 34 → EXIT` | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L176→L177 (Đúng); L179→L180 (Đúng); L181→L182 (Đúng); L187→L188 (Đúng); L192→L193 (Đúng); L198→L200 (Đúng); L202→L203 (Đúng); L212→L213 (lặp); L212→L223 (thoát vòng lặp); L215→L216 (Đúng); L215→L221 (Sai); L216→L217 (Đúng); L216→L218 (Sai); L228→L229 (lặp); L228→L235 (thoát vòng lặp); L229→L230 (Đúng); L229→L232 (Sai); L237→L238 (lặp); L237→L241 (thoát vòng lặp) |
| P2 | V2-004-WB-02 | `START → 1 → 2 → 1 → 4 → 2 → 1 → 4 → 5 → 6 → 8 → 9 → 11 → 12 → 14 → 16 → 18 → 19 → 20 → 19 → 26 → 21 → 22 → 24 → 27 → 31 → 32 → 34 → EXIT` | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L179→L180 (Đúng); L181→L186 (Sai); L187→L191 (Sai); L192→L198 (Sai); L198→L202 (Sai); L202→L206 (Sai); L212→L213 (lặp); L212→L223 (thoát vòng lặp); L215→L216 (Đúng); L216→L218 (Sai); L228→L235 (thoát vòng lặp); L237→L241 (thoát vòng lặp) |
| P3 | V2-004-WB-03 | `START → 1 → 2 → 1 → 4 → 2 → 1 → 4 → 9 → 11 → 12 → 14 → 15 → 16 → 18 → 19 → 26 → 27 → 31 → 32 → 34 → EXIT` | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L179→L187 (Sai); L187→L191 (Sai); L192→L198 (Sai); L198→L200 (Đúng); L202→L206 (Sai); L212→L223 (thoát vòng lặp); L228→L235 (thoát vòng lặp); L237→L241 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-004-WB-01 | P1 | `test_merge_speaker_profiles_merges_fields_picture_availability_answers_roles_and_mails` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_004_merge_speaker_profiles.py` | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L176→L177 (Đúng); L179→L180 (Đúng); L181→L182 (Đúng); L187→L188 (Đúng); L192→L193 (Đúng); L198→L200 (Đúng); L202→L203 (Đúng); L212→L213 (lặp); L212→L223 (thoát vòng lặp); L215→L216 (Đúng); L215→L221 (Sai); L216→L217 (Đúng); L216→L218 (Sai); L228→L229 (lặp); L228→L235 (thoát vòng lặp); L229→L230 (Đúng); L229→L232 (Sai); L237→L238 (lặp); L237→L241 (thoát vòng lặp) | Pass |
| V2-004-WB-02 | P2 | `test_merge_speaker_profiles_handles_survivor_defaults_and_empty_relations` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_004_merge_speaker_profiles.py` | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L179→L180 (Đúng); L181→L186 (Sai); L187→L191 (Sai); L192→L198 (Sai); L198→L202 (Sai); L202→L206 (Sai); L212→L213 (lặp); L212→L223 (thoát vòng lặp); L215→L216 (Đúng); L216→L218 (Sai); L228→L235 (thoát vòng lặp); L237→L241 (thoát vòng lặp) | Pass |
| V2-004-WB-03 | P3 | `test_merge_speaker_profiles_without_notes_or_merged_picture` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_004_merge_speaker_profiles.py` | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L179→L187 (Sai); L187→L191 (Sai); L192→L198 (Sai); L198→L200 (Đúng); L202→L206 (Sai); L212→L223 (thoát vòng lặp); L228→L235 (thoát vòng lặp); L237→L241 (thoát vòng lặp) | Pass |
