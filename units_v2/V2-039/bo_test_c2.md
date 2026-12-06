# V2-039 · `SpeakerMergeForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 250–316)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_039_SpeakerMergeForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 21`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-039-WB-01 | `START → 1 → 2 → 1 → 6 → 3 → 4 → 3 → 5 → 6 → 7 → 9 → 10 → 12 → 13 → 12 → EXIT → 14 → 15 → 14 → 16 → EXIT` | L257→L258 (lặp); L257→L274 (thoát vòng lặp); L260→L261 (Đúng); L260→L263 (Sai); L274→L275 (Đúng); L284→L285 (Đúng); L305→L306 (lặp); L305→thoát hàm (thoát vòng lặp); L308→L309 (Đúng); L308→L310 (Sai) |
| P2 | V2-039-WB-02 | `START → 1 → 2 → 1 → 6 → 3 → 4 → 3 → 5 → 6 → 8 → 9 → 11 → 12 → EXIT` | L257→L258 (lặp); L257→L274 (thoát vòng lặp); L260→L261 (Đúng); L260→L263 (Sai); L274→L282 (Sai); L284→L292 (Sai); L305→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-039-WB-01 | P1 | `test_speaker_merge_form_init_populates_diff_items` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_039_SpeakerMergeForm___init.py` | L257→L258 (lặp); L257→L274 (thoát vòng lặp); L260→L261 (Đúng); L260→L263 (Sai); L274→L275 (Đúng); L284→L285 (Đúng); L305→L306 (lặp); L305→thoát hàm (thoát vòng lặp); L308→L309 (Đúng); L308→L310 (Sai) | Pass |
| V2-039-WB-02 | P2 | `test_speaker_merge_form_init_omits_picture_and_availability_when_empty` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_039_SpeakerMergeForm___init.py` | L257→L258 (lặp); L257→L274 (thoát vòng lặp); L260→L261 (Đúng); L260→L263 (Sai); L274→L282 (Sai); L284→L292 (Sai); L305→thoát hàm (thoát vòng lặp) | Pass |
