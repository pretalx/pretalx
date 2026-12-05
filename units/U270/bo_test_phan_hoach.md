# U270 · `DateTimeField.to_python` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 377–386)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U270_DateTimeField_to_python.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| value | P1: None/''; P2: chuỗi datetime hợp lệ trong miền; P3: đối tượng datetime | P4: chuỗi sai định dạng; P5: datetime khi đổi sang UTC vượt năm 1..9999 | không có biên số – chỉ phân hoạch |
| thời điểm biên trên (múi giờ hiện tại America/New_York, UTC-5) | P1: <= 9999-12-31 18:59:59 local | P2: >= 9999-12-31 19:00:00 local | max-1=18:59:58, max=18:59:59, max+1=19:00:00 (ngày 9999-12-31) |
| thời điểm biên dưới (múi giờ Europe/Berlin, UTC+1) | P1: >= 0001-01-01 01:00:00 local | P2: < 0001-01-01 01:00:00 | min-1=00:59:59, min=01:00:00, min+1=01:00:01 (ngày 0001-01-01) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U270-BB-01 | value: P1 | - | value='' | trả None | Đúng như kết quả mong đợi | Pass |
| U270-BB-02 | value: P2; thời điểm biên trên: P1; thời điểm biên dưới: P1 | timezone UTC, USE_TZ=True | '2024-05-01 10:00:00' | datetime aware 2024-05-01 10:00 UTC | Đúng như kết quả mong đợi | Pass |
| U270-BB-03 | value: P3 | timezone UTC, USE_TZ=True | datetime(2024,5,1,10,0) (đối tượng datetime naive) | trả datetime aware 2024-05-01 10:00 UTC, không lỗi | Đúng như kết quả mong đợi | Pass |
| U270-BB-04 | value: P4 | - | 'not a date' | ValidationError 'Enter a valid date/time.' code='invalid' | Đúng như kết quả mong đợi | Pass |
| U270-BB-05 | value: P5 | timezone.activate('America/New_York') | datetime(9999,12,31,23,0) (đối tượng datetime) | ValidationError 'Enter a valid date/time.' code='invalid' (astimezone(UTC) gây OverflowError) | Đúng như kết quả mong đợi | Pass |
