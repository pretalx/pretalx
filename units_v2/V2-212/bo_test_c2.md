# V2-212 · `ReviewWriteSerializer.validate_submission` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/review.py` (dòng 118–123)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_212_ReviewWriteSerializer_validate_submission.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-212-WB-01 | `START → 1 → 2 → EXIT` | L119→L122 (Đúng) |
| P2 | V2-212-WB-02 | `START → 1 → 3 → EXIT` | L119→L123 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-212-WB-01 | P1 | `test_V2_212_C2_branch_L119_true_already_reviewed_raises` | user = SimpleNamespace(pk=10); submission = SimpleNamespace(code='SUB1'); serializer = _make_serializer_stub(user=user, exists_result=True) (+1 thiết lập) | Ném ngoại lệ (pytest.raises(ValidationError, match='You have already reviewed this submission.')); serializer.event.reviews.filter.assert_called_once_with(user=user, submission=submission) | L119→L122 (Đúng) | Pass |
| V2-212-WB-02 | P2 | `test_V2_212_C2_branch_L119_false_not_reviewed_returns_value` | user = SimpleNamespace(pk=10); submission = SimpleNamespace(code='SUB2'); serializer = _make_serializer_stub(user=user, exists_result=False) (+1 thiết lập) | assert result is submission; serializer.event.reviews.filter.assert_called_once_with(user=user, submission=submission) | L119→L123 (Sai) | Pass |
