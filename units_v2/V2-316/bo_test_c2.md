# V2-316 · `SpeakerTable.get_visible_submissions` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 323–335)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_316_SpeakerTable_get_visible_submissions.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-316-WB-01 | `START → 1 → 2 → 3 → EXIT` | L324→L325 (Đúng) |
| P2 | V2-316-WB-02 | `START → 1 → 3 → EXIT` | L324→L335 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-316-WB-01 | P1 | `test_v2_316_c2_branch_true_prefetches_when_missing_attr` | ordered_qs = MagicMock(); qs = MagicMock(); qs.order_by.return_value = ordered_qs (+4 thiết lập) | assert SpeakerTable.get_visible_submissions(table, rec1) == ['sub_a']; assert rec2.visible_submissions == ['sub_a'] | L324→L325 (Đúng) | Pass |
| V2-316-WB-02 | P2 | `test_v2_316_c2_branch_false_returns_cached_attr` | prefetch_mock = MagicMock(); rec = SimpleNamespace(visible_submissions=['cached_sub']); table = SimpleNamespace(event=SimpleNamespace(), user=SimpleNamespace(), paginated_rows=[… | assert SpeakerTable.get_visible_submissions(table, rec) == ['cached_sub']; prefetch_mock.assert_not_called() | L324→L335 (Sai) | Pass |
