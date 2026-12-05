# U256 · `_build_datetime` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 193–210)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U256_build_datetime.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| question.min_datetime | P1: None; P2: có | - | không có biên số – chỉ phân hoạch |
| question.max_datetime | P1: None; P2: có | - | không có biên số – chỉ phân hoạch |
| initial | P1: None/''; P2: chuỗi ISO có tz; P3: chuỗi ISO naive | P4: chuỗi không phải ISO | không có biên số – chỉ phân hoạch |
| giá trị nhập so với min/max (validator) | P1: min <= v <= max | P2: v < min; P3: v > max | min=2026-01-01T10:00: v=09:59:59, 10:00:00, 10:00:01; max=2026-01-31T18:00: v=17:59:59, 18:00:00, 18:00:01 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U256-BB-01 | min_datetime: P1; max_datetime: P1; initial: P1 | question min=max=None; event tz Europe/Berlin | initial=None | DateTimeField, widget attrs={}, initial=None, không MinDateTimeValidator/MaxDateTimeValidator | Đúng như kết quả mong đợi | Pass |
| U256-BB-02 | min_datetime: P2; max_datetime: P2; initial: P2; giá trị nhập: P1 | min=2026-01-01T10:00+00:00, max=2026-01-31T18:00+00:00; event tz Europe/Berlin | initial='2026-01-15T10:00:00+00:00'; sau đó field.clean('2026-01-15T12:00:00Z') | widget attrs min='2026-01-01T10:00:00+00:00', max='2026-01-31T18:00:00+00:00'; có 2 validator; field.initial = 2026-01-15 11:00+01:00 (Berlin); clean hợp lệ | Đúng như kết quả mong đợi | Pass |
| U256-BB-03 | initial: P3 | event tz Europe/Berlin | initial='2026-03-01T10:00:00' | Mong đợi hiểu theo tz event; thực tế astimezone coi naive là giờ máy chủ [NGHI LỖI: chuỗi naive bị diễn giải theo timezone hệ thống] | XFAIL (NGHI LỖI: chuỗi naive bị diễn giải theo timezone hệ thống) | XFAIL |
| U256-BB-04 | initial: P4 | - | initial='abc' | Raise ValueError (fromisoformat) [NGHI LỖI: không xử lý initial sai định dạng] | Đúng như kết quả mong đợi | Pass |
| U256-BB-05 | giá trị nhập: P2 | min=2026-01-01T10:00Z, max=2026-01-31T18:00Z | field.clean('2025-12-31T00:00:00Z') | ValidationError từ MinDateTimeValidator | Đúng như kết quả mong đợi | Pass |
| U256-BB-06 | giá trị nhập: P3 | min=2026-01-01T10:00Z, max=2026-01-31T18:00Z | field.clean('2026-02-15T00:00:00Z') | ValidationError từ MaxDateTimeValidator | Đúng như kết quả mong đợi | Pass |
