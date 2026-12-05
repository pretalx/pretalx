# U192 · `shred_user` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/domain/user.py` (dòng 105–131)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U192_shred_user.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U192-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 6 → EXIT` | L110→L122 (Sai); L125→L128 (lặp); L125→L129 (thoát vòng lặp) |
| P2 | U192-WB-02 | `START → 1 → 2 → EXIT` | L110→L119 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U192-WB-01 | P1 | Kịch bản dựng trong test: deletes actions files review answers feedback and user | assert events == [ ("logged_actions_delete",), ("actions_by_update", {"person": None}), ("delete_files",), ("answer_delete", 1, {"skip_log": True}), ("answer_delete", 2, {"skip_log": True}), ("feedback_delete", {"speaker__user": user}), ("signal", None, {"user": user, "db_delete": True}), ("user_de… | L110→L122 (Sai); L125→L128 (lặp); L125→L129 (thoát vòng lặp) | Pass |
| U192-WB-02 | P2 | has_submission=False; has_teams=False; has_speaker_answer=False; has_submission_answer=True | ném UserDeletionError | L110→L119 (Đúng) | Pass |
