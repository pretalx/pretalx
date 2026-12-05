# V2-218 · `AnswerOptionViewSet.perform_destroy` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/question.py` (dòng 201–208)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_218_AnswerOptionViewSet_perform_destroy.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `instance` | P1: tùy chọn chưa dùng trong câu trả lời (`instance.answers.exists() == False`) | P2: tùy chọn đã dùng trong câu trả lời (`instance.answers.exists() == True`) → `ValidationError` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-218-BB-01 | instance: P1 | `instance.answers.exists()` trả về `False`; stub `transaction.atomic` và `super().perform_destroy` | `view.perform_destroy(option_obj)` | Mở `transaction.atomic()`, gọi `option_obj.logged_actions().delete()` rồi trả về kết quả `super().perform_destroy(option_obj)` | Đúng như kết quả mong đợi | Pass |
| V2-218-BB-02 | instance: P2 | `instance.answers.exists()` trả về `True`; stub `transaction.atomic` và `super().perform_destroy` | `view.perform_destroy(option_obj)` | Ném `ValidationError("You cannot delete an option object that has been used in answers.")`; không xóa log và không gọi `super().perform_destroy` | Đúng như kết quả mong đợi | Pass |
