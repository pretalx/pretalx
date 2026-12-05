# U228 · `AvailabilitiesField._parse_availabilities_json` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 574–598)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U228_AvailabilitiesField__parse_availabilities_json.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| jsonavailabilities (chuỗi) | P1: JSON object có 'availabilities' là list | P2: JSON sai cú pháp; P3: JSON không phải object (list, số); P4: object thiếu 'availabilities'; P5: 'availabilities' không phải list; P6: None (không phải chuỗi) | không có biên số – chỉ phân hoạch |
| len(availabilities) | P1: >=0 | - | 0, 1, nom=3 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U228-BB-01 | jsonavailabilities: P1; len(availabilities): P1 | - | '{"availabilities": [{"start":"2024-01-01T10:00","end":"2024-01-01T12:00"},{"start":"2024-01-02T10:00","end":"2024-01-02T12:00"},{"start":"2024-01-03T10:00","end":"2024-01-03T12:00"}]}' | trả list 3 phần tử nguyên vẹn | Đúng như kết quả mong đợi | Pass |
| U228-BB-02 | jsonavailabilities: P2 | AvailabilitiesField() | '{abc' | ValidationError code='invalid_json', thông điệp 'Submitted availabilities are not valid JSON: ...' | Đúng như kết quả mong đợi | Pass |
| U228-BB-03 | jsonavailabilities: P3 | - | '[]' | ValidationError code='invalid_format', detail "Should be object, but is <class 'list'>" | Đúng như kết quả mong đợi | Pass |
| U228-BB-04 | jsonavailabilities: P4 | - | '{}' | ValidationError code='invalid_format', detail "`availabilities` should be a list, but is <class 'NoneType'>" | Đúng như kết quả mong đợi | Pass |
| U228-BB-05 | jsonavailabilities: P5 | - | '{"availabilities": {}}' | ValidationError code='invalid_format', detail chứa "<class 'dict'>" | Đúng như kết quả mong đợi | Pass |
| U228-BB-06 | jsonavailabilities: P6 | - | None | kỳ vọng ValidationError invalid_json; thực tế TypeError (json.loads(None) không phải ValueError) [NGHI LỖI] | XFAIL (NGHI LỖI: json.loads(None) gây TypeError, không được bắt) | XFAIL |
