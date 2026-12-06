# V2-173 · `AddSpeakerForm.add_speaker_to` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 270–281)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_173_AddSpeakerForm_add_speaker_to.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-173-WB-01 | `START → 1 → 2 → EXIT` | L271→L272 (Đúng) |
| P2 | V2-173-WB-02 | `START → 1 → 3 → 4 → 6 → EXIT` | L271→L273 (Sai); L275→L276 (Đúng) |
| P3 | V2-173-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L271→L273 (Sai); L275→L280 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-173-WB-01 | P1 | `test_c2_branch_no_speaker_data` | form = SimpleNamespace(has_speaker_data=False) | assert AddSpeakerForm.add_speaker_to(form, SimpleNamespace()) is None | L271→L272 (Đúng) | Pass |
| V2-173-WB-02 | P2 | `test_c2_branch_speaker_has_user_id` | notified = []; spk = SimpleNamespace(user_id=5); sub = SimpleNamespace(pk=1) (+1 thiết lập) | assert AddSpeakerForm.add_speaker_to(form, sub) is spk; assert notified == [((sub, spk), {'locale': 'en'})] | L271→L273 (Sai); L275→L276 (Đúng) | Pass |
| V2-173-WB-03 | P3 | `test_c2_branch_speaker_without_user_id` | invited = []; spk = SimpleNamespace(user_id=None); sub = SimpleNamespace(pk=1) (+1 thiết lập) | assert AddSpeakerForm.add_speaker_to(form, sub, user=None) is spk; assert invited == [((spk,), {'submission': sub, 'user': None})] | L271→L273 (Sai); L275→L280 (Sai) | Pass |
