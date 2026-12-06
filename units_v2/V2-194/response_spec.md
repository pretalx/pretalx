# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-194` (`SubmissionCard.draw`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/interfaces/cards.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionCard.draw` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-194 `SubmissionCard.draw`
`submission/interfaces/cards.py:107-162` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| bài | self | `Submission` | có / không có tóm tắt; có / không có ghi chú |

**Output**: nội dung vẽ lên canvas PDF

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Khung thẻ; tên loại bài (xoay 90°); mã QR tới lịch nhanh của bài; tiêu đề (≤ 200 ký tự); tên diễn giả cách nhau dấu phẩy; "<thời lượng> minutes, #<mã>, <ngôn ngữ>, <trạng thái>" |
| Có tóm tắt | Thêm tóm tắt (≤ 140 ký tự) |
| Có ghi chú | Thêm ghi chú (≤ 140 ký tự) |
