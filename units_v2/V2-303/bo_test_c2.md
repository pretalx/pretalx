# V2-303 · `queued_mail_filters` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/interfaces/filters.py` (dòng 58–79)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_303_queued_mail_filters.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-303-WB-01 | `START → 1 → 2 → 3 → EXIT` | L60→L61 (Đúng) |
| P2 | V2-303-WB-02 | `START → 1 → 3 → EXIT` | L60→L69 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-303-WB-01 | P1 | `test_V2_303_C2_branch_L60_true_not_sent` | _stub_filters(monkeypatch); result = queued_mail_filters({'sent': False}) | assert [item[0] for item in result] == ['search', 'status', 'track']; assert result[0][1]['search'] is filters_module.search_mails; assert result[1][1]['name'] == 'status' (+6 assert) | L60→L61 (Đúng) | Pass |
| V2-303-WB-02 | P2 | `test_V2_303_C2_branch_L60_false_sent_true` | _stub_filters(monkeypatch); result = queued_mail_filters({'sent': True}) | assert [item[0] for item in result] == ['search', 'track'] | L60→L69 (Sai) | Pass |
