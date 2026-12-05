# U301 · `SpeakerAvailabilityForm.save` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 200–209)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U301_SpeakerAvailabilityForm_save.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| cleaned_data | P1: có (đã validate) | P2: chưa có/rỗng | không có biên số – chỉ phân hoạch |
| 'availabilities' trong fields | P1: có | P2: không | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U301-BB-01 | cleaned_data: P1; 'availabilities' trong fields: P1 | form hợp lệ (đã is_valid) với 1 khoảng availability | form.save() | fields['availabilities'].save(speaker, data) được gọi; trả về self.speaker | Đúng như kết quả mong đợi | Pass |
| U301-BB-02 | cleaned_data: P2; 'availabilities' trong fields: P1 | form chưa gọi is_valid (không có cleaned_data) | form.save() | Trả None, không lưu | Đúng như kết quả mong đợi | Pass |
| U301-BB-03 | cleaned_data: P1; 'availabilities' trong fields: P2 | form hợp lệ nhưng khởi tạo không có field availabilities | form.save() | Trả None, không lưu | Đúng như kết quả mong đợi | Pass |
