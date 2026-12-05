# U026 · `InfoStep.done` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 218–287)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U026_InfoStep_done.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 24`, `E = 35`, `V(G) = 13`, `C2 = 24/24 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U026-WB-01 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 10 → 11 → 10 → 16 → 11 → 12 → 11 → 14 → 12 → 10 → 12 → 13 → 14 → 10 → 14 → 15 → 16 → 20 → 22 → EXIT` | L223→L228 (Sai); L228→L244 (Sai); L246→L249 (Sai); L251→L252 (Đúng); L255→L256 (Đúng); L256→L257 (lặp); L256→L268 (thoát vòng lặp); L257→L258 (Đúng); L257→L260 (Sai); L258→L256 (Sai); L258→L259 (Đúng); L260→L256 (Sai); L260→L264 (Đúng); L272→L281 (Sai); L281→L285 (Sai) |
| P2 | U026-WB-02 | `START → 1 → 2 → 3 → 4 → 8 → 16 → 17 → 18 → EXIT` | L223→L226 (Đúng); L228→L230 (Đúng); L251→L268 (Sai); L272→L273 (Đúng); L273→L274 (Đúng) |
| P3 | U026-WB-03 | `START → 1 → 3 → 4 → 8 → 16 → 17 → 19 → EXIT` | L223→L228 (Sai); L228→L230 (Đúng); L251→L268 (Sai); L272→L273 (Đúng); L273→L278 (Sai) |
| P4 | U026-WB-04 | `START → 1 → 3 → 4 → 8 → 16 → 20 → 21 → EXIT` | L223→L228 (Sai); L228→L230 (Đúng); L251→L268 (Sai); L272→L281 (Sai); L281→L282 (Đúng) |
| P5 | U026-WB-05 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 16 → 20 → 22 → EXIT` | L223→L228 (Sai); L228→L244 (Sai); L246→L249 (Sai); L251→L252 (Đúng); L255→L268 (Sai); L272→L281 (Sai); L281→L285 (Sai) |
| P6 | U026-WB-06 | `START → 1 → 3 → 5 → 6 → 8 → 16 → 20 → 22 → EXIT` | L223→L228 (Sai); L228→L244 (Sai); L246→L247 (Đúng); L251→L268 (Sai); L272→L281 (Sai); L281→L285 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U026-WB-01 | P1 | Kịch bản dựng trong test: info step done handles resource formset branches | assert deleted == [5]; assert saved_resources == [new_resource_obj]; assert new_resource_obj.submission is submission | L223→L228 (Sai); L228→L244 (Sai); L246→L249 (Sai); L251→L252 (Đúng); L255→L256 (Đúng); L256→L257 (lặp); L256→L268 (thoát vòng lặp); L257→L258 (Đúng); L257→L260 (Sai); L258→L256 (Sai); L258→L259 (Đúng); L260→L256 (Sai); L260→L264 (Đúng); L272→L281 (Sai); L281→L285 (Sai) | Pass |
| U026-WB-02 | P2 | draft=True; verified=False; access_code='CODE1' | expected_state=SubmissionStates.DRAFT; expected_snippet='Confirm your email' ¦ assert instance.event is event; assert instance.state == expected_state; assert instance.access_code == access_code; … (+4 assert) | L223→L226 (Đúng); L228→L230 (Đúng); L251→L268 (Sai); L272→L273 (Đúng); L273→L274 (Đúng) | Pass |
| U026-WB-03 | P3 | draft=False; verified=False; access_code=None | expected_state=SubmissionStates.SUBMITTED; expected_snippet='Confirm your email' ¦ assert instance.event is event; assert instance.state == expected_state; assert instance.access_code == access_code; … (+4 assert) | L223→L228 (Sai); L228→L230 (Đúng); L251→L268 (Sai); L272→L273 (Đúng); L273→L278 (Sai) | Pass |
| U026-WB-04 | P4 | draft=True; verified=True; access_code=None | expected_state=SubmissionStates.DRAFT; expected_snippet='draft was saved' ¦ assert instance.event is event; assert instance.state == expected_state; assert instance.access_code == access_code; … (+4 assert) | L223→L228 (Sai); L228→L230 (Đúng); L251→L268 (Sai); L272→L281 (Sai); L281→L282 (Đúng) | Pass |
| U026-WB-05 | P5 | Kịch bản dựng trong test: info step done skips invalid resource formset | assert request.submission is submission | L223→L228 (Sai); L228→L244 (Sai); L246→L249 (Sai); L251→L252 (Đúng); L255→L268 (Sai); L272→L281 (Sai); L281→L285 (Sai) | Pass |
| U026-WB-06 | P6 | draft=False; initial_state=SubmissionStates.DRAFT | expect_submit_draft=True ¦ assert len(draft_calls) == 1; assert invite_calls == []; assert draft_calls == []; … (+1 assert) | L223→L228 (Sai); L228→L244 (Sai); L246→L247 (Đúng); L251→L268 (Sai); L272→L281 (Sai); L281→L285 (Sai) | Pass |
