# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-356` (`SubmissionSignup.post`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/submission.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionSignup.post` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-356 `SubmissionSignup.post`
`orga/views/submission.py:969-975` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.capacity_form` | thuộc tính `self` | `Form` | hợp lệ (`is_valid() == True`); không hợp lệ (`is_valid() == False`) |
| `self.request` | thuộc tính `self` | `HttpRequest` | request hiện tại dùng cho `messages.success` |
| `self.submission.orga_urls.signup` | thuộc tính `self` | `str` | URL trang signup để chuyển hướng khi lưu thành công |
| `request`, `*args`, `**kwargs` | tham số | `HttpRequest`, `tuple`, `dict` | tham số chuyển tiếp cho `self.get(request, *args, **kwargs)` khi form không hợp lệ |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.capacity_form.is_valid()` là `True` | Gọi `form.save()`, gọi `messages.success(self.request, phrases.base.saved)`, trả về `HttpResponseRedirect` tới `self.submission.orga_urls.signup` |
| `self.capacity_form.is_valid()` là `False` | Không gọi `form.save()` hay `messages.success`, trả về kết quả `self.get(request, *args, **kwargs)` |
