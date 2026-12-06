# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-328` (`SubmissionTypeView.delete_handler`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/cfp.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionTypeView.delete_handler` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-328 `SubmissionTypeView.delete_handler`
`orga/views/cfp.py:651-665` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.object` | thuộc tính `self` | SubmissionType | có thể xóa (`can_delete_submission_type(self.object) == True`); không thể xóa (`can_delete_submission_type(self.object) == False`) |
| `request`, `*args`, `**kwargs` | tham số | HttpRequest, tuple, dict | đối tượng HTTP request và tham số định tuyến truyền cho `super().delete_handler` hoặc `self.delete_view` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `can_delete_submission_type(self.object)` là `False` | Gửi `messages.error(request, _("This session type is in use in a proposal and cannot be deleted."))` và trả về `self.delete_view(request, *args, **kwargs)` |
| `can_delete_submission_type(self.object)` là `True` và `super().delete_handler` thành công | Trả về kết quả của `super().delete_handler(request, *args, **kwargs)`, không gọi `messages.error` |
| `can_delete_submission_type(self.object)` là `True` nhưng `super().delete_handler` phát sinh `ProtectedError` | Bắt `ProtectedError`, gửi `messages.error(request, ...)` và trả về `self.delete_view(request, *args, **kwargs)` |
