# U180 · `SubmissionSerializer.get_tags` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/submission.py` (dòng 269–277)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U180_SubmissionSerializer_get_tags.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| context['public_tags'] | P1: thiếu (mặc định True); P2: True; P3: False |  | không có biên số – chỉ phân hoạch |
| obj.tags | P1: tag public; P2: tag private; P3: không tag |  | số tag: 0, 1, 2 |
| expand 'tags' | P1: không expand; P2: expand=tags |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U180-BB-01 | public_tags: P1; tags: P1; expand: P1 | Submission có t1 (is_public=True) | context={} | Trả về [t1.pk] | Đúng như kết quả mong đợi | Pass |
| U180-BB-02 | public_tags: P2; tags: P2; expand: P1 | Submission chỉ có t2 private | context={'public_tags': True} | Trả về [] | Đúng như kết quả mong đợi | Pass |
| U180-BB-03 | public_tags: P3; tags: P2; expand: P2 | Submission chỉ có t2 private; ?expand=tags | context={'public_tags': False} | Trả về [{'id': t2.pk, 'tag': ..., 'color': ...}] | Đúng như kết quả mong đợi | Pass |
