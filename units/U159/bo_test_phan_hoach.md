# U159 · `daterange_es` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/text/daterange.py` (dòng 37–59)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U159_daterange_es.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| quan hệ date_from / date_to | P1: cùng ngày; P2: cùng tháng khác ngày; P3: cùng năm khác tháng | P4: khác năm → '' (hàm gọi dùng định dạng chung) | mốc: cùng ngày (Δ=0), Δ=1 ngày; 30/04→01/05; 31/12→01/01 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U159-BB-01 | quan hệ date_from / date_to: P2 | translation.activate('es') | date_from=2025-05-10, date_to=2025-05-12 | Trả về '10 - 12 de mayo de 2025' | Đúng như kết quả mong đợi | Pass |
| U159-BB-02 | quan hệ date_from / date_to: P2 (đảo ngược) | translation.activate('es') | date_from=2025-05-07, date_to=2025-05-05 | Trả về '7 - 5 de mayo de 2025' (không kiểm tra thứ tự) | Đúng như kết quả mong đợi | Pass |
| U159-BB-03 | quan hệ date_from / date_to: P3 | translation.activate('es') | date_from=2025-03-10, date_to=2025-05-12 | Trả về '10 de marzo - 12 de mayo de 2025' | Đúng như kết quả mong đợi | Pass |
| U159-BB-04 | quan hệ date_from / date_to: P4 | translation.activate('es') | date_from=2024-06-01, date_to=2025-06-01 | Trả về '' | Đúng như kết quả mong đợi | Pass |
