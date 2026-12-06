# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-005` (`activitylog_object_parts`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/log.py`

Dưới đây là đặc tả Input / Output của unit `activitylog_object_parts` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-005 `activitylog_object_parts`
`common/log.py:504-560` · hàm · V(G) 14

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `activitylog.content_object` | DB | đối tượng | `Submission`; `SubmissionComment`; `Review`; `Question`; `AnswerOption`; `Answer` (có / không gắn bài); `CfP`; `MailTemplate`; `QueuedMail`; `SpeakerProfile`; `Event`; loại khác (có / không có URL chung) |

**Output**: bộ ba `(text, url, link_text)`; chuỗi do người dùng nhập đều được escape HTML

| Điều kiện | Kết quả |
|---|---|
| `Submission` | Nhãn loại bài; URL trang bài phía ban tổ chức; tiêu đề bài |
| `SubmissionComment` | Nhãn loại bài; URL trang bình luận + `#comment-<pk>`; tiêu đề bài |
| `Review` | Nhãn loại bài; URL trang review của bài; tiêu đề bài |
| `Question` | "Custom field"; URL câu hỏi; nội dung câu hỏi |
| `AnswerOption` | "Custom field"; URL câu hỏi chứa lựa chọn; nội dung câu hỏi |
| `Answer` | "Response to custom field"; URL bài nếu có bài, ngược lại URL câu hỏi; nội dung câu hỏi |
| `CfP` | `""`; URL trang văn bản CfP; "Call for Proposals" |
| `MailTemplate` | "Email template"; URL mẫu thư; tiêu đề thư |
| `QueuedMail` | "Email"; URL thư; tiêu đề thư |
| `SpeakerProfile` | "Speaker"; URL hồ sơ phía ban tổ chức; tên hiển thị |
| `Event` | "Event"; URL trang quản trị sự kiện; tên sự kiện |
| Loại khác có URL chung | `""`; URL đó; chuỗi biểu diễn của đối tượng |
| Loại khác không có URL | `("", "", "")` |
| `link_text` rỗng | `link_text` = `url` |
