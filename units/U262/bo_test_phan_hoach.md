# U262 · `TemplateFlowStep.get_context_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 113–126)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U262_TemplateFlowStep_get_context_data.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| kwargs truyền vào | P1: rỗng; P2: đã có khóa step/event/... (không bị ghi đè) | - | không có biên số – chỉ phân hoạch |
| step.is_applicable(request) | P1: True (đưa vào cfp_flow); P2: False (loại) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U262-BB-01 | kwargs truyền vào: P1; step.is_applicable(request): P1 | event với flow mặc định, request GET ở step 'info' | get_context_data() | Trả dict có step=self, event=self.event, prev_url, next_url, cfp_flow = list các step áp dụng (có step 'info') | Đúng như kết quả mong đợi | Pass |
| U262-BB-02 | kwargs truyền vào: P2; step.is_applicable(request): P2 | như trên; event không có câu hỏi nên step 'questions' không áp dụng | get_context_data(step='X') | kwargs['step']=='X' (setdefault không ghi đè); cfp_flow không chứa step 'questions' | Đúng như kết quả mong đợi | Pass |
