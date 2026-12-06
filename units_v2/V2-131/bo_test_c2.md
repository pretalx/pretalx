# V2-131 · `V1SubmitterAccessCodeSerializer.to_representation` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/access_code.py` (dòng 97–120)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_131_V1SubmitterAccessCodeSerializer_to_representation.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 10`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-131-WB-01 | `START → 1 → 2 → 4 → 5 → 7 → EXIT` | L108→L109 (Đúng); L113→L114 (Đúng) |
| P2 | V2-131-WB-02 | `START → 1 → 3 → 4 → 6 → 7 → EXIT` | L108→L111 (Sai); L113→L118 (Sai) |
| P3 | V2-131-WB-03 | `START → 1 → 3 → 4 → 6 → 7 → EXIT` | L108→L111 (Sai); L113→L118 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-131-WB-01 | P1 | `test_V2_131_C2_both_true` | s = _make_serializer(monkeypatch, request=SimpleNamespace()); inst = SimpleNamespace(tracks=_make_rel(SimpleNamespace(pk=1)), submission_types=_make_re…; data = s.to_representation(inst) | assert data == {'track': {'expanded': 'track'}, 'submission_type': {'expanded': 'st'}} | L108→L109 (Đúng); L113→L114 (Đúng) | Pass |
| V2-131-WB-02 | P2 | `test_V2_131_C2_both_false_with_objects` | s = _make_serializer(monkeypatch, request=SimpleNamespace()); inst = SimpleNamespace(tracks=_make_rel(SimpleNamespace(pk=1)), submission_types=_make_re…; data = s.to_representation(inst) | assert data == {'track': 1, 'submission_type': 2} | L108→L111 (Sai); L113→L118 (Sai) | Pass |
| V2-131-WB-03 | P3 | `test_V2_131_C2_both_false_with_none` | s = _make_serializer(monkeypatch, request=None); inst = SimpleNamespace(tracks=_make_rel(None), submission_types=_make_rel(None)); data = s.to_representation(inst) | assert data == {'track': None, 'submission_type': None} | L108→L111 (Sai); L113→L118 (Sai) | Pass |
