# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-302` (`deliver_payload`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/mail/domain/smtp.py`

Dưới đây là đặc tả Input / Output của unit `deliver_payload` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-302 `deliver_payload`
`mail/domain/smtp.py:202-238` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `to` | tham số | str hoặc list | sau lọc (U121) rỗng; còn địa chỉ |
| `event`, `subject`, `body`, `html`, `reply_to`, `cc`, `bcc`, `attachments` | tham số | — | — |
| backend SMTP | môi trường | — | gửi được; lỗi |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không còn người nhận | Không gửi, không lỗi |
| Còn lại | Dựng thư với người gửi, reply-to, backend theo U078 và gửi đồng bộ |
| Backend lỗi | Ném lại lỗi của backend |
