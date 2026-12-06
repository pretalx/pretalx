# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-381` (`replace_question_options`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/domain/question.py`

Dưới đây là đặc tả Input / Output của unit `replace_question_options` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-381 `replace_question_options`
`submission/domain/question.py:30-39` · hàm · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `question` | tham số từ khóa | `Question` | đối tượng câu hỏi có `question.options` hỗ trợ `.all().delete()` và `.create(**option_data)` |
| `options_data` | tham số từ khóa | `list[dict]` | rỗng `[]`; danh sách có ≥ 1 dict thuộc tính tùy chọn hợp lệ (`answer`, tùy chọn `position`, `identifier`); không hợp lệ (`None` / phần tử không phải dict) |

**Output**: `None` (tác dụng phụ trong `transaction.atomic()`)

| Điều kiện | Kết quả |
|---|---|
| `options_data` rỗng `[]` | Xóa toàn bộ tùy chọn cũ (`question.options.all().delete()`), không gọi `create`, trả `None` |
| `options_data` có ≥ 1 phần tử | Xóa toàn bộ tùy chọn cũ rồi gọi `question.options.create(**option_data)` lần lượt cho từng phần tử trong giao dịch `transaction.atomic()`, trả `None` |
| `options_data` là `None` | Sau khi xóa tùy chọn cũ, ném `TypeError` khi duyệt vòng lặp (giao dịch rollback) |
