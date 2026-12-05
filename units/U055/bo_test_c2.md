# U055 · `ReviewDashboard.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 143–212)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U055_ReviewDashboard_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 24`, `E = 32`, `V(G) = 10`, `C2 = 18/18 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U055-WB-01 | `START → 2 → 3 → 2 → 15 → 3 → 5 → 8 → 10 → 11 → 12 → 11 → 14 → 12 → 11 → 12 → 13 → 15 → 16 → 17 → 18 → 20 → EXIT` | L151→L152 (lặp); L151→L180 (thoát vòng lặp); L152→L154 (Sai); L165→L170 (Sai); L170→L173 (Sai); L176→L177 (lặp); L176→L179 (thoát vòng lặp); L177→L176 (Sai); L177→L178 (Đúng); L180→L181 (Đúng); L194→L195 (Đúng); L200→L204 (Sai) |
| P2 | U055-WB-02 | `START → 2 → 3 → 2 → 15 → 3 → 4 → 3 → 5 → 7 → 5 → 8 → 9 → 15 → 17 → 18 → 19 → EXIT` | L151→L152 (lặp); L151→L180 (thoát vòng lặp); L152→L153 (Đúng); L152→L154 (Sai); L165→L168 (Đúng); L165→L170 (Sai); L170→L171 (Đúng); L180→L194 (Sai); L194→L195 (Đúng); L200→L201 (Đúng) |
| P3 | U055-WB-03 | `START → 2 → 3 → 2 → 15 → 3 → 5 → 15 → 17 → 21 → EXIT` | L151→L152 (lặp); L151→L180 (thoát vòng lặp); L152→L154 (Sai); L180→L194 (Sai); L194→L206 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U055-WB-01 | P1 | Kịch bản dựng trong test: review dashboard post non pending warns unmailed speakers | assert result == "get-ok"; assert state_calls == [ ( "S1", review_views.SubmissionStates.ACCEPTED, {"person": request.user, "orga": True}, ) ]; assert "Guest" in warning_msgs[0]; … (+2 assert) | L151→L152 (lặp); L151→L180 (thoát vòng lặp); L152→L154 (Sai); L165→L170 (Sai); L170→L173 (Sai); L176→L177 (lặp); L176→L179 (thoát vòng lặp); L177→L176 (Sai); L177→L178 (Đúng); L180→L181 (Đúng); L194→L195 (Đúng); L200→L204 (Sai) | Pass |
| U055-WB-02 | P2 | Kịch bản dựng trong test: review dashboard post pending and error mix | assert result == "get-ok"; assert pending_calls == [ ("OK1", review_views.SubmissionStates.ACCEPTED), ("OK2", review_views.SubmissionStates.REJECTED), ]; assert "1 proposals were accepted, 1 proposals were rejected." in success_msgs[0]; … (+1 assert) | L151→L152 (lặp); L151→L180 (thoát vòng lặp); L152→L153 (Đúng); L152→L154 (Sai); L165→L168 (Đúng); L165→L170 (Sai); L170→L171 (Đúng); L180→L194 (Sai); L194→L195 (Đúng); L200→L201 (Đúng) | Pass |
| U055-WB-03 | P3 | Kịch bản dựng trong test: review dashboard post all failed | assert result == "get-err"; assert "all 1 proposals" in error_msgs[0] | L151→L152 (lặp); L151→L180 (thoát vòng lặp); L152→L154 (Sai); L180→L194 (Sai); L194→L206 (Sai) | Pass |
