# U095 · `_scan_markdown_state` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/preview.py` (dòng 27–41)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U095_scan_markdown_state.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| text | P1: ''; P2: văn bản thường; P3: có '`'; P4: có ']('; P5: có '\n' | - | len(text): 0, 1, 2 |
| state ban đầu | P1: _STATE_TEXT(0); P2: _STATE_LINK_TARGET(1); P3: _STATE_CODE(2) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U095-BB-01 | text: P1; state ban đầu: P3 | - | text='', state=2 | 2 (giữ nguyên) | Đúng như kết quả mong đợi | Pass |
| U095-BB-02 | text: P2; state ban đầu: P1 | - | text='abc', state=0 | 0 | Đúng như kết quả mong đợi | Pass |
| U095-BB-03 | text: P3; state ban đầu: P3 | - | text='abc`', state=2 | 0 (đóng code) | Đúng như kết quả mong đợi | Pass |
| U095-BB-04 | text: P4; state ban đầu: P1 | - | text='[a](x', state=0 | 1 (LINK_TARGET) | Đúng như kết quả mong đợi | Pass |
| U095-BB-05 | text: P5; state ban đầu: P2 | - | text='x\nabc', state=1 | 0 ('\n' reset về TEXT) | Đúng như kết quả mong đợi | Pass |
