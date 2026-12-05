# U169 · `QuestionView.get_context_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 383–413)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U169_QuestionView_get_context_data.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| 'form' trong context | P1: có -> thêm formset; P2: không | - | không có biên số – chỉ phân hoạch |
| self.action | P1: 'list'; P2: 'detail'; P3: 'update'/'create' | - | không có biên số – chỉ phân hoạch |
| has_create_permission | P1: True -> create_url; P2: False | - | không có biên số – chỉ phân hoạch |
| self.object | P1: có câu hỏi -> thêm thống kê trả lời; P2: None -> trả sớm | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U169-BB-01 | 'form' trong context: P2; self.action: P1; has_create_permission: P1; self.object: P2 | orga có quyền tạo; action list | GET danh sách câu hỏi | context['tablist']=={'sessions':'Sessions','speakers':'Speakers'}; context['tables'] có 2 bảng; context['create_url'] có; không có 'formset', 'grouped_answers_json' | Đúng như kết quả mong đợi | Pass |
| U169-BB-02 | has_create_permission: P2 | user không có quyền tạo; action list | GET danh sách câu hỏi | Có 'tablist', 'tables'; 'create_url' không có trong context | Đúng như kết quả mong đợi | Pass |
| U169-BB-03 | self.action: P2; self.object: P1 | câu hỏi q có 2 câu trả lời; action detail | GET chi tiết | Có các khóa từ question_answer_summary; 'grouped_answers_json' là chuỗi JSON của list grouped_answers; có 'base_search_url','filterset','filter_table_name'; không có 'tablist' | Đúng như kết quả mong đợi | Pass |
| U169-BB-04 | 'form' trong context: P1; self.action: P3 | câu hỏi q đã có; action update | GET trang sửa | Có 'formset' và 'grouped_answers_json'; không có 'base_search_url' | Đúng như kết quả mong đợi | Pass |
