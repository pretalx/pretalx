# V2-126 · `QuestionOrgaForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 440–461)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_126_QuestionOrgaForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 13`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-126-WB-01 | `START → 1 → 3 → 5 → 6 → 8 → 9 → EXIT` | L448→L450 (Sai); L450→L453 (Sai); L454→L460 (Sai) |
| P2 | V2-126-WB-02 | `START → 1 → 2 → 3 → 4 → 6 → 7 → 9 → EXIT` | L448→L449 (Đúng); L450→L451 (Đúng); L454→L458 (Đúng) |
| P3 | V2-126-WB-03 | `START → 1 → 3 → 4 → 6 → 7 → 9 → EXIT` | L448→L450 (Sai); L450→L451 (Đúng); L454→L458 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-126-WB-01 | P1 | `test_c2_submission_with_tracks_and_subtypes` | event = _make_event(has_active_tracks=True, sub_type_count=1); inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None); form = QuestionOrgaForm(event=event, instance=inst) | assert 'is_visible_to_reviewers' in form.fields; assert form.fields['tracks'].queryset == 'tracks_qs'; assert form.fields['submission_types'].queryset == 'subtypes_qs' (+1 assert) | L448→L450 (Sai); L450→L453 (Sai); L454→L460 (Sai) | Pass |
| V2-126-WB-02 | P2 | `test_c2_reviewer_pops_all_three` | event = _make_event(has_active_tracks=True, sub_type_count=1); inst = SimpleNamespace(target=QuestionTarget.REVIEWER, event=None); form = QuestionOrgaForm(event=event, instance=inst) | assert 'is_visible_to_reviewers' not in form.fields; assert 'tracks' not in form.fields; assert 'submission_types' not in form.fields (+1 assert) | L448→L449 (Đúng); L450→L451 (Đúng); L454→L458 (Đúng) | Pass |
| V2-126-WB-03 | P3 | `test_c2_submission_without_tracks_and_without_subtypes` | event = _make_event(has_active_tracks=False, sub_type_count=0); inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None); form = QuestionOrgaForm(event=event, instance=inst) | assert 'is_visible_to_reviewers' in form.fields; assert 'tracks' not in form.fields; assert 'submission_types' not in form.fields | L448→L450 (Sai); L450→L451 (Đúng); L454→L458 (Đúng) | Pass |
