# U342 · `_channel_luminance` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/ui.py` (dòng 112–113)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U342_channel_luminance.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U342-BB-03 | Biên | c (kênh màu chuẩn hoá 0..1): min=0 | - | c=0 | Trả về 0.0 | Đúng như kết quả mong đợi | Pass |
| U342-BB-04 | Biên | c (kênh màu chuẩn hoá 0..1): ngưỡng=0.03928 | - | c=0.03928 | ≈ 0.0030402 (nhánh tuyến tính) | Đúng như kết quả mong đợi | Pass |
| U342-BB-05 | Biên | c (kênh màu chuẩn hoá 0..1): max=1 | - | c=1 | Trả về 1.0 | Đúng như kết quả mong đợi | Pass |
| U342-BB-06 | Cận biên | c (kênh màu chuẩn hoá 0..1): min+1=0.01 | - | c=0.01 | ≈ 0.000774 | Đúng như kết quả mong đợi | Pass |
| U342-BB-07 | Cận biên | c (0.00..1.00): cận biên dưới ngưỡng = 0.03 (2 chữ số, bước 0.01) | - | c=0.03 | ≈ 0.0023220 (nhánh c <= 0.03928) | Đúng như kết quả mong đợi | Pass |
| U342-BB-08 | Cận biên | c (0.00..1.00): cận biên trên ngưỡng = 0.04 (2 chữ số, bước 0.01) | - | c=0.04 | ≈ 0.0030955 (nhánh c > 0.03928) | Đúng như kết quả mong đợi | Pass |
| U342-BB-09 | Cận biên | c (kênh màu chuẩn hoá 0..1): max-1=0.99 | - | c=0.99 | ≈ 0.9774019 | Đúng như kết quả mong đợi | Pass |
| U342-BB-10 | Cận biên | c (kênh màu chuẩn hoá 0..1): P3 / min-1 / max+1 | - | c=-0.01; c=1.01 | ≈ -0.000774; ≈ 1.0229 (không chặn miền) | Đúng như kết quả mong đợi | Pass |
