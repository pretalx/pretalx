# V2-304 · `WriteTeamsMailForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 44–61)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_304_WriteTeamsMailForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-304-WB-01 | `START → 1 → 2 → EXIT` | L53→L54 (Đúng) |
| P2 | V2-304-WB-02 | `START → 1 → 3 → EXIT` | L53→L59 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-304-WB-01 | P1 | `test_V2_304_C2_branch_L53_true_grouped_choices` | r1 = SimpleNamespace(pk=1, name='Rev'); o1 = SimpleNamespace(pk=2, name='Org'); form, exclude_calls = _run_init(monkeypatch, reviewer_teams=[r1], other_teams=[o1], all_t… (+1 thiết lập) | assert 'skip_queue' not in form.fields; assert exclude_calls == [{'is_reviewer': True}]; assert len(choices) == 2 (+2 assert) | L53→L54 (Đúng) | Pass |
| V2-304-WB-02 | P2 | `test_V2_304_C2_branch_L53_false_flat_choices` | o1 = SimpleNamespace(pk=2, name='Org'); form, exclude_calls = _run_init(monkeypatch, reviewer_teams=[], other_teams=[o1], all_tea… | assert 'skip_queue' not in form.fields; assert exclude_calls == [{'is_reviewer': True}]; assert form.fields['recipients'].choices == [(2, 'Org')] | L53→L59 (Sai) | Pass |
