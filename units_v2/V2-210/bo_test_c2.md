# V2-210 · `FeedbackWriteSerializer.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/feedback.py` (dòng 26–30)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_210_FeedbackWriteSerializer___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-210-WB-01 | `START → 1 → 2 → EXIT` | L28→L29 (Đúng) |
| P2 | V2-210-WB-02 | `START → 1 → EXIT` | L28→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-210-WB-01 | P1 | `test_feedback_write_serializer_init_with_event_sets_querysets` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_210_FeedbackWriteSerializer___init.py` | L28→L29 (Đúng) | Pass |
| V2-210-WB-02 | P2 | `test_feedback_write_serializer_init_without_event_keeps_empty_querysets` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_210_FeedbackWriteSerializer___init.py` | L28→thoát hàm (Sai) | Pass |
