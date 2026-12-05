# U342 · `_channel_luminance` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/ui.py` (dòng 112–113)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U342_channel_luminance.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| c (kênh màu chuẩn hoá 0..1) | P1: c <= 0.03928 → c/12.92; P2: c > 0.03928 → ((c+0.055)/1.055)^2.4 | P3: ngoài [0,1] (không kiểm tra) | min-1=-0.01, min=0, min+1=0.01, ngưỡng-=0.03927, ngưỡng=0.03928, ngưỡng+=0.03929, nom=0.5, max-1=0.99, max=1, max+1=1.01 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U342-BB-01 | c (kênh màu chuẩn hoá 0..1): P1 | - | c=0.02 | ≈ 0.0015480 (c/12.92) | Đúng như kết quả mong đợi | Pass |
| U342-BB-02 | c (kênh màu chuẩn hoá 0..1): P2 | - | c=0.5 | ≈ 0.2140411 | Đúng như kết quả mong đợi | Pass |
