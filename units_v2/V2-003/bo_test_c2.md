# V2-003 · `SpeakerProfileForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 31–150)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_003_SpeakerProfileForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 31`, `E = 45`, `V(G) = 16`, `C2 = 30/30 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-003-WB-01 | `START → 1 → 2 → 3 → 5 → 6 → 7 → 6 → 12 → 8 → 9 → 8 → 13 → 10 → 13 → 18 → 13 → 14 → 15 → 17 → 19 → 20 → 21 → 23 → 24 → 23 → 26 → 24 → 23 → 26 → 27 → 26 → 30 → 28 → 30 → 31 → 30 → 32 → EXIT` | L56→L57 (Đúng); L62→L65 (Sai); L74→L75 (Đúng); L74→L84 (Sai); L77→L78 (Đúng); L77→L86 (Sai); L79→L86 (Sai); L86→L102 (Sai); L86→L87 (Đúng); L90→L92 (Sai); L104→L105 (Đúng); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L125→L132 (Đúng); L125→L145 (Sai); L137→L145 (Sai); L145→L146 (Đúng); L145→L148 (Sai); L148→thoát hàm (Sai) |
| P2 | V2-003-WB-02 | `START → 1 → 2 → 3 → 4 → 6 → 7 → 8 → 9 → 10 → 11 → 13 → 14 → 15 → 16 → 19 → 20 → 21 → 22 → 26 → 30 → 32 → EXIT` | L56→L57 (Đúng); L62→L63 (Đúng); L74→L75 (Đúng); L77→L78 (Đúng); L79→L80 (Đúng); L86→L87 (Đúng); L90→L91 (Đúng); L104→L105 (Đúng); L115→L116 (Đúng); L125→L145 (Sai); L145→L148 (Sai); L148→thoát hàm (Sai) |
| P3 | V2-003-WB-03 | `START → 1 → 2 → 3 → 5 → 6 → 12 → 13 → 18 → 19 → 20 → 21 → 23 → 24 → 23 → 26 → 24 → 23 → 24 → 25 → 26 → 27 → 28 → 29 → 30 → 31 → 32 → EXIT` | L56→L57 (Đúng); L62→L65 (Sai); L74→L84 (Sai); L86→L102 (Sai); L104→L105 (Đúng); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L122→L123 (Đúng); L125→L132 (Đúng); L137→L138 (Đúng); L145→L146 (Đúng); L148→thoát hàm (Sai) |
| P4 | V2-003-WB-04 | `START → 1 → 3 → 5 → 6 → 12 → 13 → 18 → 19 → 21 → 23 → 24 → 23 → 26 → 24 → 23 → 26 → 30 → 31 → 32 → EXIT` | L56→L62 (Sai); L62→L65 (Sai); L74→L84 (Sai); L86→L102 (Sai); L104→L115 (Sai); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L125→L145 (Sai); L145→L146 (Đúng); L148→thoát hàm (Sai) |
| P5 | V2-003-WB-05 | `START → 1 → 2 → 3 → 5 → 6 → 12 → 13 → 18 → 19 → 20 → 21 → 23 → 24 → 23 → 26 → 24 → 23 → 26 → 30 → 31 → 32 → 33 → EXIT` | L56→L57 (Đúng); L62→L65 (Sai); L74→L84 (Sai); L86→L102 (Sai); L104→L105 (Đúng); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L125→L145 (Sai); L145→L146 (Đúng); L148→L149 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-003-WB-01 | P1 | `test_speaker_profile_form_init_orga_locale_fallback_and_empty_suggestions` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_003_SpeakerProfileForm___init.py` | L56→L57 (Đúng); L62→L65 (Sai); L74→L75 (Đúng); L74→L84 (Sai); L77→L78 (Đúng); L77→L86 (Sai); L79→L86 (Sai); L86→L102 (Sai); L86→L87 (Đúng); L90→L92 (Sai); L104→L105 (Đúng); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L125→L132 (Đúng); L125→L145 (Sai); L137→L145 (Sai); L145→L146 (Đúng); L145→L148 (Sai); L148→thoát hàm (Sai) | Pass |
| V2-003-WB-02 | P2 | `test_speaker_profile_form_init_orga_with_locale_email_and_field_configuration` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_003_SpeakerProfileForm___init.py` | L56→L57 (Đúng); L62→L63 (Đúng); L74→L75 (Đúng); L77→L78 (Đúng); L79→L80 (Đúng); L86→L87 (Đúng); L90→L91 (Đúng); L104→L105 (Đúng); L115→L116 (Đúng); L125→L145 (Sai); L145→L148 (Sai); L148→thoát hàm (Sai) | Pass |
| V2-003-WB-03 | P3 | `test_speaker_profile_form_init_without_email_or_locale_and_with_suggestions` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_003_SpeakerProfileForm___init.py` | L56→L57 (Đúng); L62→L65 (Sai); L74→L84 (Sai); L86→L102 (Sai); L104→L105 (Đúng); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L122→L123 (Đúng); L125→L132 (Đúng); L137→L138 (Đúng); L145→L146 (Đúng); L148→thoát hàm (Sai) | Pass |
| V2-003-WB-04 | P4 | `test_speaker_profile_form_init_without_instance_or_event_and_with_existing_email_help` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_003_SpeakerProfileForm___init.py` | L56→L62 (Sai); L62→L65 (Sai); L74→L84 (Sai); L86→L102 (Sai); L104→L115 (Sai); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L125→L145 (Sai); L145→L146 (Đúng); L148→thoát hàm (Sai) | Pass |
| V2-003-WB-05 | P5 | `test_speaker_profile_form_init_resets_invalid_availabilities_on_bound_form` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_003_SpeakerProfileForm___init.py` | L56→L57 (Đúng); L62→L65 (Sai); L74→L84 (Sai); L86→L102 (Sai); L104→L105 (Đúng); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L125→L145 (Sai); L145→L146 (Đúng); L148→L149 (Đúng) | Pass |
