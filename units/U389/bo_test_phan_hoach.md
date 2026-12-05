# U389 · `TalkSlot.frab_slug` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/models/slot.py` (dòng 233–241)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U389_TalkSlot_frab_slug.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| submission.title (sau chuẩn hóa) | P1: ASCII có khoảng trắng/ký tự đặc biệt; P2: có dấu (bỏ dấu NFD); P3: kết quả rỗng (chỉ ký tự không ASCII/ký tự đặc biệt) |  | độ dài slug-title: 0, 1, nhiều |
| id_suffix | P1: ''; P2: '-0','-1' (present_multiple_times, nhiều slot) |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U389-BB-01 | title: P1; id_suffix: P1 | Event slug 'conf', submission pk 42 | title 'Hello World!'; slot.frab_slug | 'conf-42-hello-world' | Đúng như kết quả mong đợi | Pass |
| U389-BB-02 | title: P2; id_suffix: P2 | Flag present_multiple_times; submission pk 42 có 2 slot, slot sau | title 'Ünïcödé Talk'; slot.frab_slug | 'conf-42-1-unicode-talk' | Đúng như kết quả mong đợi | Pass |
