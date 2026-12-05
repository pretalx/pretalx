# U049 · `set_submission_state` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/submission.py` (dòng 190–265)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U049_set_submission_state.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 21`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U049-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → EXIT` | L208→L212 (Sai); L216→L217 (Đúng); L221→L224 (Sai); L227→L232 (Đúng); L237→L241 (Đúng); L245→L246 (Đúng); L254→L258 (Đúng) |
| P2 | U049-WB-02 | `START → 1 → 3 → 6 → 8 → 10 → 13 → EXIT` | L208→L212 (Sai); L216→L224 (Sai); L227→L235 (Sai); L237→L245 (Sai); L245→L260 (Sai) |
| P3 | U049-WB-03 | `START → 1 → 2 → EXIT` | L208→L209 (Đúng) |
| P4 | U049-WB-04 | `START → 1 → 3 → 4 → 5 → EXIT` | L208→L212 (Sai); L216→L217 (Đúng); L221→L222 (Đúng) |
| P5 | U049-WB-05 | `START → 1 → 3 → 4 → 6 → 8 → 9 → 10 → 11 → 13 → EXIT` | L208→L212 (Sai); L216→L217 (Đúng); L221→L224 (Sai); L227→L235 (Sai); L237→L241 (Đúng); L245→L246 (Đúng); L254→L260 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U049-WB-01 | P1 | previous=SubmissionStates.ACCEPTED; new_state=SubmissionStates.REJECTED | expect_featured_clear=True; expect_on_commit=True; expect_mail=True; expect_log=True ¦ assert sub.state == new_state; assert sub.pending_state is None; assert bool(on_commits) is expect_on_commit; … (+7 assert) | L208→L212 (Sai); L216→L217 (Đúng); L221→L224 (Sai); L227→L232 (Đúng); L237→L241 (Đúng); L245→L246 (Đúng); L254→L258 (Đúng) | Pass |
| U049-WB-02 | P2 | previous=SubmissionStates.DRAFT; new_state=SubmissionStates.SUBMITTED | expect_featured_clear=False; expect_on_commit=False; expect_mail=False; expect_log=False ¦ assert sub.state == new_state; assert sub.pending_state is None; assert bool(on_commits) is expect_on_commit; … (+7 assert) | L208→L212 (Sai); L216→L224 (Sai); L227→L235 (Sai); L237→L245 (Sai); L245→L260 (Sai) | Pass |
| U049-WB-03 | P3 | Kịch bản dựng trong test: noop when same state | assert pending_calls == [(sub, None)] | L208→L209 (Đúng) | Pass |
| U049-WB-04 | P4 | Kịch bản dựng trong test: raises on veto | ném SubmissionError | L208→L212 (Sai); L216→L217 (Đúng); L221→L222 (Đúng) | Pass |
| U049-WB-05 | P5 | previous=SubmissionStates.CONFIRMED; new_state=SubmissionStates.ACCEPTED | expect_featured_clear=False; expect_on_commit=True; expect_mail=False; expect_log=True ¦ assert sub.state == new_state; assert sub.pending_state is None; assert bool(on_commits) is expect_on_commit; … (+7 assert) | L208→L212 (Sai); L216→L217 (Đúng); L221→L224 (Sai); L227→L235 (Sai); L237→L241 (Đúng); L245→L246 (Đúng); L254→L260 (Sai) | Pass |
