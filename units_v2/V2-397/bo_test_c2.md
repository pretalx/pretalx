# V2-397 · `is_speaker` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/rules.py` (dòng 67–71)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_397_is_speaker.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-397-WB-01 | `START → 1 → 2 → EXIT` | L69→L70 (Đúng) |
| P2 | V2-397-WB-02 | `START → 1 → 3 → EXIT` | L69→L71 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-397-WB-01 | P1 | `test_V2_397_C2_L69_true_guard_returns_false` | user = SimpleNamespace(pk=1, is_anonymous=False); anon = SimpleNamespace(pk=None, is_anonymous=True) | assert is_speaker(user, None) is False; assert is_speaker(user, SimpleNamespace(submission=None)) is False; assert is_speaker(user, _make_submission(adding=True, speaker_user_ids=[1])) is False (+1 assert) | L69→L70 (Đúng) | Pass |
| V2-397-WB-02 | P2 | `test_V2_397_C2_L69_false_checks_speakers_loop` | user = SimpleNamespace(pk=5, is_anonymous=False) | assert is_speaker(user, _make_submission(speaker_user_ids=[])) is False; assert is_speaker(user, _make_submission(speaker_user_ids=[5])) is True; assert is_speaker(user, _make_submission(speaker_user_ids=[3, 5])) is Tru… | L69→L71 (Sai) | Pass |
