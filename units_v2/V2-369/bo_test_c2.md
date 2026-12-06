# V2-369 · `SpeakerProfile.get_instance_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/models/profile.py` (dòng 242–257)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_369_SpeakerProfile_get_instance_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-369-WB-01 | `START → 1 → 3 → EXIT` | L244→L255 (Sai) |
| P2 | V2-369-WB-02 | `START → 1 → 2 → 3 → EXIT` | L244→L245 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-369-WB-01 | P1 | `test_V2_369_C2_branch_L244_false_adding_skips_data` | profile = _make_profile(monkeypatch, adding=True); result = profile.get_instance_data() | assert result == {'base': 1} | L244→L255 (Sai) | Pass |
| V2-369-WB-02 | P2 | `test_V2_369_C2_branch_L244_true_not_adding_populates_data` | profile = _make_profile(monkeypatch, adding=False, name='Speaker', email='s@example.com',…; result = profile.get_instance_data() | assert result == {'base': 1, 'name': 'Speaker', 'email': 's@example.com', 'user_email': 'u@example.com', 'pro… | L244→L245 (Đúng) | Pass |
