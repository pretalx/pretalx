# U281 · `_is_samesite_referer` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/redirect.py` (dòng 17–28)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U281_is_samesite_referer.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Header Referer | P1: URL tuyệt đối cùng scheme & host:port | P2: vắng; P3: rỗng/tương đối (thiếu scheme/netloc); P4: khác scheme; P5: khác host; P6: cùng host khác port | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U281-BB-01 | Header Referer: P1 | request https Host 'pretalx.example.com' | Referer 'https://pretalx.example.com/orga/' | Trả True | Đúng như kết quả mong đợi | Pass |
| U281-BB-02 | Header Referer: P2 | request https Host 'pretalx.example.com' | không có header Referer | Trả False | Đúng như kết quả mong đợi | Pass |
| U281-BB-03 | Header Referer: P3 | request https Host 'pretalx.example.com' | Referer: '' và Referer: '/orga/' | Trả False | Đúng như kết quả mong đợi | Pass |
| U281-BB-04 | Header Referer: P4 | request https Host 'pretalx.example.com' | Referer 'http://pretalx.example.com/' | Trả False | Đúng như kết quả mong đợi | Pass |
| U281-BB-05 | Header Referer: P5 | request https Host 'pretalx.example.com' | Referer 'https://evil.com/' | Trả False | Đúng như kết quả mong đợi | Pass |
| U281-BB-06 | Header Referer: P6 | request https Host 'pretalx.example.com' | Referer 'https://pretalx.example.com:8443/' | Trả False | Đúng như kết quả mong đợi | Pass |
