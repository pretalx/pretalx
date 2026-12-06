# V2-358 · `create_speaker_profile` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/domain/profile.py` (dòng 21–41)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_358_create_speaker_profile.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-358-WB-01 | `START → 1 → 2 → EXIT` | L25→L26 (Đúng) |
| P2 | V2-358-WB-02 | `START → 1 → 3 → EXIT` | L25→L27 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-358-WB-01 | P1 | `test_create_speaker_profile_requires_email_or_name` | profile_domain.create_speaker_profile(SimpleNamespace(pk=1)) | Ném ngoại lệ (pytest.raises(ValueError, match='requires an email or a name')) | L25→L26 (Đúng) | Pass |
| V2-358-WB-02 | P2 | `test_create_speaker_profile_saves_and_logs` | created = []; event = SimpleNamespace(pk=10); log_user = SimpleNamespace(pk=99) (+1 thiết lập) | assert result is created[0]; assert result.saved is True; assert result.kwargs == {'event': event, 'name': 'Ada Lovelace', 'email': 'ada@example.com', 'locale': 'en', … (+1 assert) | L25→L27 (Sai) | Pass |
