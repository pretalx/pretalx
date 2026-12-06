# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-041` (`questions_for_user`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/domain/queries/question.py`

Dưới đây là đặc tả Input / Output của unit `questions_for_user` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-041 `questions_for_user`
`submission/domain/queries/question.py:53-90` · hàm · V(G) 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` | vô danh; đăng nhập |
| quyền trong `event` | DB | — | reviewer không có quyền sửa bài (được / không được xem tên diễn giả); `update_question`; `orga_list_question`; `list_question`; không quyền nào |
| giới hạn nhóm của câu hỏi | DB | — | không giới hạn; thuộc nhóm của người dùng; nhóm khác |

**Output**: QuerySet câu hỏi (không trùng)

| Điều kiện | Kết quả |
|---|---|
| Reviewer giới hạn, được xem tên | Câu hỏi đang hoạt động hiển thị cho reviewer hoặc dành cho reviewer |
| Reviewer giới hạn, không được xem tên | Câu hỏi công khai |
| `update_question` hoặc `orga_list_question` | Mọi câu hỏi |
| `list_question` | Câu hỏi công khai |
| Không quyền nào | Rỗng |
| — Lọc nhóm | Vô danh: chỉ câu hỏi không giới hạn nhóm; đăng nhập: không giới hạn hoặc thuộc nhóm của mình |
