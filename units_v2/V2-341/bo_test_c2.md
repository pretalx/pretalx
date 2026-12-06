# V2-341 · `ComposeTeamsMail.form_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 600–607)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_341_ComposeTeamsMail_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-341-WB-01 | `START → 1 → 2 → EXIT` | L601→L602 (Đúng) |
| P2 | V2-341-WB-02 | `START → 1 → 3 → EXIT` | L601→L603 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-341-WB-01 | P1 | `test_c2_branch_L601_to_L602_preview_true` | expected = HttpResponse('preview-ok'); super_mock = MagicMock(return_value=expected); view = ComposeTeamsMail() (+3 thiết lập) | assert result is expected; super_mock.assert_called_once_with(form); form.save.assert_not_called() | L601→L602 (Đúng) | Pass |
| V2-341-WB-02 | P2 | `test_c2_branch_L601_to_L603_preview_false` | msg_calls = []; redirect_calls = []; sentinel = object() (+5 thiết lập) | assert result is sentinel; form.save.assert_called_once_with(); assert msg_calls == [(view.request, '3 emails have been sent.')] (+1 assert) | L601→L603 (Sai) | Pass |
