# V2-358 · `create_speaker_profile` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/domain/profile.py` (dòng 21–41)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_358_create_speaker_profile.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-358-WB-01 | `START → 1 → 2 → EXIT` | L25→L26 (Đúng) |
| P2 | V2-358-WB-02 | `START → 1 → 3 → EXIT` | L25→L27 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-358-WB-01 | P1 | `test_create_speaker_profile_requires_email_or_name` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_358_create_speaker_profile.py` | L25→L26 (Đúng) | Pass |
| V2-358-WB-02 | P2 | `test_create_speaker_profile_saves_and_logs` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_358_create_speaker_profile.py` | L25→L27 (Sai) | Pass |
