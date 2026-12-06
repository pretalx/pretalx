# V2-352 · `SubmissionSpeakers.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 475–478)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_352_SubmissionSpeakers_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-352-WB-01 | `START → 1 → 3 → EXIT` | L476→L478 (Sai) |
| P2 | V2-352-WB-02 | `START → 1 → 2 → EXIT` | L476→L477 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-352-WB-01 | P1 | `test_c2_branch_L476_to_L478_has_perm_calls_super` | sentinel = object(); super_mock = MagicMock(return_value=sentinel); view = SubmissionSpeakers() (+3 thiết lập) | assert result is sentinel; super_mock.assert_called_once_with(req, 1, key='val') | L476→L478 (Sai) | Pass |
| V2-352-WB-02 | P2 | `test_c2_branch_L476_to_L477_no_perm_raises_http404` | super_mock = MagicMock(); view = SubmissionSpeakers(); view.object = SimpleNamespace(pk=1) (+2 thiết lập) | Ném ngoại lệ (pytest.raises(Http404)); super_mock.assert_not_called() | L476→L477 (Đúng) | Pass |
