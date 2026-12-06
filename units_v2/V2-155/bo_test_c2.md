# V2-155 · `read_config_files` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/settings/config.py` (dòng 100–121)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_155_read_config_files.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-155-WB-01 | `START → 1 → 2 → 6 → EXIT` | L101→L102 (Đúng) |
| P2 | V2-155-WB-02 | `START → 1 → 3 → 4 → 6 → EXIT` | L101→L105 (Sai); L105→L108 (Đúng) |
| P3 | V2-155-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L101→L105 (Sai); L105→L110 (Sai) |
| P4 | V2-155-WB-04 | `START → 1 → 3 → 5 → 6 → EXIT` | L101→L105 (Sai); L105→L110 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-155-WB-01 | P1 | `test_c2_l101_true_reads_env_config_file` | cfg_path = tmp_path / 'pretalx.cfg'; cfg_path.write_text('[section]\nkey = val\n', encoding='utf-8'); config = MagicMock() (+1 thiết lập) | assert returned_cfg is config; assert files == [cfg_path]; config.read_file.assert_called_once() (+1 assert) | L101→L102 (Đúng) | Pass |
| V2-155-WB-02 | P2 | `test_c2_l105_true_skips_default_config_files` | config = MagicMock(); returned_cfg, files = read_config_files(config) | assert returned_cfg is config; assert files == []; config.read_file.assert_not_called() (+1 assert) | L101→L105 (Sai); L105→L108 (Đúng) | Pass |
| V2-155-WB-03 | P3 | `test_c2_l105_false_reads_default_locations` | config = MagicMock(); config.read.return_value = ['/etc/pretalx/pretalx.cfg', '/tmp/pretalx.cfg']; returned_cfg, files = read_config_files(config) (+1 thiết lập) | assert returned_cfg is config; assert files == [Path('/etc/pretalx/pretalx.cfg'), Path('/tmp/pretalx.cfg')]; assert len(args[0]) == 3 (+1 assert) | L101→L105 (Sai); L105→L110 (Sai) | Pass |
| V2-155-WB-04 | P4 | `test_c2_l105_false_no_default_files_found` | config = MagicMock(); config.read.return_value = []; returned_cfg, files = read_config_files(config) | assert returned_cfg is config; assert files == [] | L101→L105 (Sai); L105→L110 (Sai) | Pass |
