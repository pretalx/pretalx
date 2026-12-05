# U252 · `is_deletable_speaker_profile` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/rules.py` (dòng 45–55)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U252_is_deletable_speaker_profile.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U252-WB-01 | `START → 2 → 4 → 6 → 8 → EXIT` | L48→L50 (Sai); L50→L52 (Sai); L53→L55 (Sai) |
| P2 | U252-WB-02 | `START → 2 → 3 → EXIT` | L48→L49 (Đúng) |
| P3 | U252-WB-03 | `START → 2 → 4 → 5 → EXIT` | L48→L50 (Sai); L50→L51 (Đúng) |
| P4 | U252-WB-04 | `START → 2 → 4 → 6 → 7 → EXIT` | L48→L50 (Sai); L50→L52 (Sai); L53→L54 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U252-WB-01 | P1 | has_submissions=False | expected=True ¦ assert rules.is_deletable_speaker_profile(None, profile) is expected | L48→L50 (Sai); L50→L52 (Sai); L53→L55 (Sai) | Pass |
| U252-WB-02 | P2 | Kịch bản dựng trong test: rejects non speaker profile | assert rules.is_deletable_speaker_profile(None, SimpleNamespace()) is False | L48→L49 (Đúng) | Pass |
| U252-WB-03 | P3 | Kịch bản dựng trong test: rejects unmanaged profile | assert rules.is_deletable_speaker_profile(None, profile) is False | L48→L50 (Sai); L50→L51 (Đúng) | Pass |
| U252-WB-04 | P4 | submission_count=0 | expected=True ¦ assert rules.is_deletable_speaker_profile(None, profile) is expected | L48→L50 (Sai); L50→L52 (Sai); L53→L54 (Đúng) | Pass |
