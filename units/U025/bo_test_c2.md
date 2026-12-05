# U025 · `missing_questions_for_speaker` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/queries/question.py` (dòng 137–182)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U025_missing_questions_for_speaker.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 23`, `V(G) = 9`, `C2 = 16/16 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U025-WB-01 | `START → 1 → 2 → 3 → 4 → 3 → 9 → 4 → 3 → 4 → 5 → 6 → 5 → 7 → 4 → 7 → 8 → 9 → 10 → 11 → 12 → 11 → 14 → 12 → 11 → 12 → 13 → EXIT` | L151→L152 (Đúng); L160→L161 (lặp); L160→L169 (thoát vòng lặp); L161→L160 (thoát vòng lặp); L161→L162 (lặp); L162→L163 (Đúng); L162→L164 (Sai); L165→L161 (Sai); L165→L166 (Đúng); L169→L170 (Đúng); L178→L179 (lặp); L178→L182 (thoát vòng lặp); L180→L178 (Sai); L180→L181 (Đúng) |
| P2 | U025-WB-02 | `START → 1 → 9 → 14 → EXIT` | L151→L169 (Sai); L169→L182 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U025-WB-01 | P1 | Kịch bản dựng trong test: covers submission and speaker questions | assert result == [q_sub_missing, q_spk_missing] | L151→L152 (Đúng); L160→L161 (lặp); L160→L169 (thoát vòng lặp); L161→L160 (thoát vòng lặp); L161→L162 (lặp); L162→L163 (Đúng); L162→L164 (Sai); L165→L161 (Sai); L165→L166 (Đúng); L169→L170 (Đúng); L178→L179 (lặp); L178→L182 (thoát vòng lặp); L180→L178 (Sai); L180→L181 (Đúng) | Pass |
| U025-WB-02 | P2 | Kịch bản dựng trong test: handles empty submissions and questions | assert result == [] | L151→L169 (Sai); L169→L182 (Sai) | Pass |
