# V2-247 · `Command.build_cfp_stage` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/management/commands/create_test_event.py` (dòng 168–229)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_247_Command_build_cfp_stage.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 13`, `V(G) = 4`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-247-WB-01 | `START → 1 → 2 → 3 → 2 → 4 → 5 → 6 → 5 → 7 → 8 → 9 → 8 → EXIT` | L207→L208 (Đúng); L207→L214 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-247-WB-01 | P1 | `test_build_cfp_stage_creates_submissions_and_adds_extra_speakers` | cmd = _make_command(monkeypatch); fixed_now = datetime(2025, 5, 15, 12, 0, tzinfo=timezone.utc); talk_type = SimpleNamespace(name='Talk') (+6 thiết lập) | assert len(created_submissions) == 53; assert len(added_speakers) == 5; assert all((sub.submission_time >= fixed_now - timedelta(days=20) for sub in created_submissions)) | L207→L208 (Đúng); L207→L214 (Sai) | Pass |
