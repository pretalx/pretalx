# U267 · `check_pillow_webp` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/checks.py` (dòng 247–266)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U267_check_pillow_webp.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| app_configs | P1: None/[] → kiểm tra | P2: list khác rỗng → [] | không có biên số – chỉ phân hoạch |
| PIL.features.check('webp') | P1: True → [] | P2: False → W005 | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U267-BB-01 | app_configs: P1; PIL.features.check('webp'): P1 | mock features.check('webp') → True | app_configs=None | Trả về [] | Đúng như kết quả mong đợi | Pass |
| U267-BB-02 | app_configs: P2 | mock features.check trả False | app_configs=[<AppConfig>] | Trả về []; features.check không được gọi | Đúng như kết quả mong đợi | Pass |
| U267-BB-03 | app_configs: P1; PIL.features.check('webp'): P2 | mock features.check('webp') → False | app_configs=None | Trả về list 1 CheckMessage level=WARNING, id='pretalx.W005', msg bắt đầu 'Pillow is installed without WebP support' | Đúng như kết quả mong đợi | Pass |
