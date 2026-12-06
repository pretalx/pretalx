# V2-202 · `ScheduleFeed.get_object` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/feed.py` (dòng 18–21)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_202_ScheduleFeed_get_object.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-202-WB-01 | `START → 1 → 2 → EXIT` | L19→L20 (Đúng) |
| P2 | V2-202-WB-02 | `START → 1 → 3 → EXIT` | L19→L21 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-202-WB-01 | P1 | `test_c2_no_perm_branch_true` | event = SimpleNamespace(slug='conf'); request = SimpleNamespace(event=event, user=SimpleNamespace(has_perm=MagicMock(return_val…; ScheduleFeed.get_object(SimpleNamespace(), request) | Ném ngoại lệ (pytest.raises(Http404)) | L19→L20 (Đúng) | Pass |
| V2-202-WB-02 | P2 | `test_c2_has_perm_branch_false` | event = SimpleNamespace(slug='conf'); request = SimpleNamespace(event=event, user=SimpleNamespace(has_perm=MagicMock(return_val… | assert ScheduleFeed.get_object(SimpleNamespace(), request) is event | L19→L21 (Sai) | Pass |
