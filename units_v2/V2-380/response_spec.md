# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-380` (`signed_up_submission_codes`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/domain/queries/submission.py`

Dưới đây là đặc tả Input / Output của unit `signed_up_submission_codes` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-380 `signed_up_submission_codes`
`submission/domain/queries/submission.py:391-398` · hàm · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | đối tượng sự kiện hợp lệ |
| `user` | tham số | `User` | `user.is_anonymous = True` (ẩn danh) hoặc `False` (đã đăng nhập) |
| kết quả `signed_up_submissions_for_user(event, user)` | dữ liệu đầu vào | `QuerySet` | rỗng hoặc có ≥ 1 đề xuất đã đăng ký (hỗ trợ `.values_list("code", flat=True).distinct()`) |

**Output**: `set[str]`

| Điều kiện | Kết quả |
|---|---|
| `user.is_anonymous` là `True` | Trả về tập rỗng `set()`, không truy vấn `signed_up_submissions_for_user` |
| `user.is_anonymous` là `False` | Trả về `set` các mã `"code"` duy nhất từ `signed_up_submissions_for_user(event, user).values_list("code", flat=True).distinct()` |
