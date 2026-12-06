# V2-223 · `TrackViewSet.perform_destroy` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/submission.py` (dòng 601–611)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_223_TrackViewSet_perform_destroy.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-223-WB-01 | `START → 1 → 2 → EXIT` | L602→L603 (Đúng) |
| P2 | V2-223-WB-02 | `START → 1 → 3 → EXIT` | L602→L606 (Sai) |
| P3 | V2-223-WB-03 | `START → 1 → 3 → 4 → EXIT` | L602→L606 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-223-WB-01 | P1 | `test_v2_223_c2_branch_l602_true_cannot_delete` | view = object.__new__(TrackViewSet); view.perform_destroy(SimpleNamespace(pk=1)) | Ném ngoại lệ (pytest.raises(serializers.ValidationError)) | L602→L603 (Đúng) | Pass |
| V2-223-WB-02 | P2 | `test_v2_223_c2_branch_l602_false_super_succeeds` | called = []; view = object.__new__(TrackViewSet); inst = SimpleNamespace(pk=2) (+1 thiết lập) | assert called == [inst] | L602→L606 (Sai) | Pass |
| V2-223-WB-03 | P3 | `test_v2_223_c2_branch_l608_except_protected_error` | view = object.__new__(TrackViewSet); view.perform_destroy(SimpleNamespace(pk=3)) | Ném ngoại lệ (pytest.raises(serializers.ValidationError)); assert isinstance(exc_info.value.__cause__, ProtectedError) | L602→L606 (Sai) | Pass |
