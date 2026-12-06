# V2-349 · `SpeakerPasswordReset.get_object` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/speaker.py` (dòng 243–247)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_349_SpeakerPasswordReset_get_object.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-349-WB-01 | `START → 1 → 2 → EXIT` | L245→L246 (Đúng) |
| P2 | V2-349-WB-02 | `START → 1 → 3 → EXIT` | L245→L247 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-349-WB-01 | P1 | `test_c2_branch_L245_to_L246_no_user_raises_http404` | view = SpeakerPasswordReset(); view.get_object() | Ném ngoại lệ (pytest.raises(Http404)) | L245→L246 (Đúng) | Pass |
| V2-349-WB-02 | P2 | `test_c2_branch_L245_to_L247_has_user_returns_speaker` | speaker = SimpleNamespace(user=SimpleNamespace(pk=5)); view = SpeakerPasswordReset() | assert view.get_object() is speaker | L245→L247 (Sai) | Pass |
