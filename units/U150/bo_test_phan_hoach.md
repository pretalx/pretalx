# U150 · `PretalxCeleryExceptionReporter.get_extra_intro` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/exceptions.py` (dòng 89–99)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U150_PretalxCeleryExceptionReporter_get_extra_intro.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.celery_args | P1: tuple độ dài 2 (cargs, ckwargs) | P2: None/rỗng → ''; P3: độ dài !=2 → '' | len: 1, 2, 3 |
| Input [self] → cargs | P1: iterable chuỗi khác rỗng → nối ', '; P2: rỗng → bỏ; P3: không iterable (int) → in nguyên | P4: iterable chứa phần tử không phải str; P5: str (bị tách từng ký tự) | không có biên số – chỉ phân hoạch |
| ckwargs | P1: dict khác rỗng → in 'Task kwargs'; P2: rỗng/None → bỏ | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U150-BB-01 | self.celery_args: P1; cargs: P2; ckwargs: P2 | celery_args=([], {}) | get_extra_intro() | Trả về '' | Đúng như kết quả mong đợi | Pass |
| U150-BB-02 | self.celery_args: P1; cargs: P3; ckwargs: P2 | celery_args=(5, None) | get_extra_intro() | Trả về '\nTask args: 5' | Đúng như kết quả mong đợi | Pass |
| U150-BB-03 | self.celery_args: P2 | reporter tạo với celery_args=None | get_extra_intro() | Trả về '' | Đúng như kết quả mong đợi | Pass |
| U150-BB-04 | cargs: P4 | celery_args=([1, 2], {}) | get_extra_intro() | Mong đợi '\nTask args: 1, 2'; thực tế ', '.join([1,2]) ném TypeError (sequence item 0: expected str instance) [NGHI LỖI: tham số task kiểu int (pk) làm hỏng báo cáo lỗi] | XFAIL (NGHI LỖI: tham số task kiểu int (pk) làm hỏng báo cáo lỗi) | XFAIL |
| U150-BB-05 | cargs: P5 | celery_args=('abc', {}) | get_extra_intro() | Mong đợi '\nTask args: abc'; thực tế trả '\nTask args: a, b, c' [NGHI LỖI: chuỗi bị coi là iterable] | XFAIL (NGHI LỖI: chuỗi bị coi là iterable) | XFAIL |
