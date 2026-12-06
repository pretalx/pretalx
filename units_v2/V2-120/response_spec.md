# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-120` (`ReviewSubmission.form_valid`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/review.py`

Dưới đây là đặc tả Input / Output của unit `ReviewSubmission.form_valid` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-120 `ReviewSubmission.form_valid`
`orga/views/review.py:679-691` · phương thức · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| form câu hỏi | self | form | hợp lệ; không |
| form tag | self | form hoặc rỗng | không có; hợp lệ; không hợp lệ |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Form câu hỏi không hợp lệ | Thông báo lỗi lưu; hiển thị lại form |
| Có form tag không hợp lệ | Thông báo lỗi lưu; hiển thị lại form |
| Còn lại | Lưu review; lưu câu trả lời gắn với review; lưu tag nếu có form tag; kết quả của lớp cha |
