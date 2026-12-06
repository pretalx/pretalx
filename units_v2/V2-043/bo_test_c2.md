# V2-043 · `SpeakerOrgaSerializer.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/speaker.py` (dòng 115–124)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_043_SpeakerOrgaSerializer___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 14`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-043-WB-01 | `START → 1 → 2 → 3 → 2 → EXIT → 3 → 4 → 3 → 5 → 7 → 2 → EXIT` | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L123 (Sai); L123→L118 (Sai) |
| P2 | V2-043-WB-02 | `START → 1 → 2 → 3 → 2 → EXIT → 3 → 4 → 3 → 5 → 6 → EXIT` | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L122 (Đúng) |
| P3 | V2-043-WB-03 | `START → 1 → 2 → 3 → 2 → EXIT → 3 → 4 → 3 → 5 → 7 → 8 → EXIT` | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L123 (Sai); L123→L124 (Đúng) |
| P4 | V2-043-WB-04 | `START → 1 → EXIT` | L117→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-043-WB-01 | P1 | `test_speaker_orga_serializer_init_configures_cfp_fields[True-False-True-False]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_043_SpeakerOrgaSerializer___init.py` | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L123 (Sai); L123→L118 (Sai) | Pass |
| V2-043-WB-02 | P2 | `test_speaker_orga_serializer_init_configures_cfp_fields[False-False-False-None]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_043_SpeakerOrgaSerializer___init.py` | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L122 (Đúng) | Pass |
| V2-043-WB-03 | P3 | `test_speaker_orga_serializer_init_configures_cfp_fields[True-True-True-True]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_043_SpeakerOrgaSerializer___init.py` | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L123 (Sai); L123→L124 (Đúng) | Pass |
| V2-043-WB-04 | P4 | `test_speaker_orga_serializer_init_without_event_keeps_availabilities` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_043_SpeakerOrgaSerializer___init.py` | L117→thoát hàm (Sai) | Pass |
