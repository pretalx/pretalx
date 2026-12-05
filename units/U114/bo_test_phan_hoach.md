# U114 · `generic_event_prefetch` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/domain/queries/log.py` (dòng 14–45)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U114_generic_event_prefetch.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Các FK của model trong apps.get_models() | P1: có FK 'event'→Event; P2: có FK 'submission'→Submission; P3: có FK 'question'→Question; P4: kết hợp P1-P3 + FK 'user'→User | P5: không có FK qualifying (chỉ 'user' hoặc không FK) → loại; P6: FK tên 'event' nhưng trỏ model khác → loại | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U114-BB-01 | Các FK của model trong apps.get_models(): P1 | registry app đầy đủ của pretalx; model Room (FK event→Event) | gọi generic_event_prefetch() | Trả về GenericPrefetch lookup 'content_object'; có queryset Room._base_manager.select_related('event__cfp') | Đúng như kết quả mong đợi | Pass |
| U114-BB-02 | Các FK của model trong apps.get_models(): P2 | model Resource (chỉ FK submission→Submission) | gọi generic_event_prefetch() | Có queryset Resource với select_related('submission__event__cfp') | Đúng như kết quả mong đợi | Pass |
| U114-BB-03 | Các FK của model trong apps.get_models(): P3 | model AnswerOption (chỉ FK question→Question) | gọi generic_event_prefetch() | Có queryset AnswerOption với select_related('question__event__cfp') | Đúng như kết quả mong đợi | Pass |
| U114-BB-04 | Các FK của model trong apps.get_models(): P4 | model Review (FK submission→Submission, user→User) | gọi generic_event_prefetch() | Queryset Review select_related gồm 'submission__event__cfp' và 'user' (đường dẫn qualifying trước, 'user' sau) | Đúng như kết quả mong đợi | Pass |
| U114-BB-05 | Các FK của model trong apps.get_models(): P5 | model chỉ có FK user (vd ProfilePicture) hoặc không có FK | gọi generic_event_prefetch() | Model không xuất hiện trong danh sách queryset | Đúng như kết quả mong đợi | Pass |
| U114-BB-06 | Các FK của model trong apps.get_models(): P6 | mock apps.get_models trả model giả có FK tên 'event' → Room | gọi generic_event_prefetch() | Model giả bị loại; ContentType.objects.get_for_models được gọi chỉ với các model hợp lệ | Đúng như kết quả mong đợi | Pass |
