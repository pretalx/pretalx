# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-222` (`SubmissionTypeViewSet.perform_destroy`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/views/submission.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionTypeViewSet.perform_destroy` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-222 `SubmissionTypeViewSet.perform_destroy`
`api/views/submission.py:569-579` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `instance` | tham số | `SubmissionType` | có thể xoá (`can_delete_submission_type(instance) == True`, không bị `ProtectedError`); không thể xoá (`can_delete_submission_type(instance) == False`); hoặc phát sinh `ProtectedError` khi `super().perform_destroy(instance)` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `can_delete_submission_type(instance)` là `True` và `super().perform_destroy(instance)` không lỗi | Gọi `super().perform_destroy(instance)`, trả về `None` |
| `can_delete_submission_type(instance)` là `False` | Ném `serializers.ValidationError("This session type is in use in a proposal and cannot be deleted.")`, không gọi `super().perform_destroy` |
| `super().perform_destroy(instance)` ném `ProtectedError` | Ném `serializers.ValidationError("This session type is in use in a proposal and cannot be deleted.")` với nguyên nhân (`__cause__`) là `ProtectedError` |
