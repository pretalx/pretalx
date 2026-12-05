# U098 · `QuestionView.base_search_url` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 362–381)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U098_QuestionView_base_search_url.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.object | P1: câu hỏi target 'submission'; P2: target 'speaker' | P3: None; P4: target 'reviewer' -> None | không có biên số – chỉ phân hoạch |
| GET role | P1: 'accepted'; P2: 'confirmed'; P3: khác/rỗng -> không thêm state | - | không có biên số – chỉ phân hoạch |
| GET track / submission_type | P1: có giá trị; P2: rỗng/thiếu | P3: chứa ký tự đặc biệt '&','#' (không được encode) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U098-BB-01 | self.object: P1; GET role: P1; GET track / submission_type: P1 | câu hỏi id=12 target submission; event demo | GET ?role=accepted&track=3&submission_type=4 | '/orga/event/demo/submissions/?state=accepted&state=confirmed&track=3&submission_type=4&question_12=' | Đúng như kết quả mong đợi | Pass |
| U098-BB-02 | GET role: P2; GET track / submission_type: P2 | như trên | GET ?role=confirmed | '/orga/event/demo/submissions/?state=confirmed&question_12=' | Đúng như kết quả mong đợi | Pass |
| U098-BB-03 | GET role: P3 | như trên | GET ?role=foo | '/orga/event/demo/submissions/?question_12=' (không thêm state) | Đúng như kết quả mong đợi | Pass |
| U098-BB-04 | self.object: P2 | câu hỏi id=7 target speaker | GET ?role=accepted&track=3 | '/orga/event/demo/speakers/?question_7=' (bỏ qua role/track) | Đúng như kết quả mong đợi | Pass |
| U098-BB-05 | self.object: P3 | view.object=None | base_search_url | None | Đúng như kết quả mong đợi | Pass |
| U098-BB-06 | self.object: P4 | câu hỏi target 'reviewer' | base_search_url | None | Đúng như kết quả mong đợi | Pass |
| U098-BB-07 | GET track / submission_type: P3 | câu hỏi submission id=12 | GET ?track=1%26state%3Drejected | Mong đợi giá trị track được URL-encode; thực tế URL chứa 'track=1&state=rejected&' [NGHI LỖI: không encode tham số GET khi ghép URL] | XFAIL (NGHI LỖI: không encode tham số GET khi ghép URL) | XFAIL |
