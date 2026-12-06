# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-002` (`SubmissionOrgaForm.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/interfaces/forms/submission.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionOrgaForm.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-002 `SubmissionOrgaForm.__init__`
`submission/interfaces/forms/submission.py:320-417` · phương thức · V(G) 18

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | có / không có tag; có / không có track hoạt động; 1 / nhiều ngôn ngữ nội dung; tính năng `present_multiple_times` bật / tắt |
| `anonymise` | tham số | bool | False; True |
| `instance` | kwargs | `Submission` hoặc `None` | mới; đã lưu (trạng thái được chấp nhận / khác; có / không có slot trong lịch nháp); dữ liệu ẩn danh có / không |
| `initial` | kwargs | dict hoặc `None` | — |
| loại bài của sự kiện | DB | — | 1; nhiều |

**Output**: form bài phía ban tổ chức

| Điều kiện | Kết quả |
|---|---|
| Bài đã lưu có slot trong lịch nháp | Giá trị đầu `room`, `start`, `end` lấy từ slot sớm nhất |
| `anonymise` | Giá trị đầu mỗi trường: giá trị ẩn danh nếu khác rỗng, không thì giá trị gốc, không thì `""`; form gắn với bài trống mới |
| Bài mới, không `anonymise` | Có trường `state` (bỏ lựa chọn `DRAFT`, mặc định `SUBMITTED`) |
| Còn lại | Không có trường `state` |
| Bài mới (gồm cả chế độ `anonymise`) hoặc ở trạng thái được chấp nhận | Thêm trường `room` (phòng hiển thị), `start`, `end` (không bắt buộc) |
| Sự kiện không có tag | Không có trường `tags`; có tag thì `tags` không bắt buộc, chỉ tag của sự kiện |
| Tính năng `present_multiple_times` tắt | Không có `slot_count` |
| Không có track hoạt động | Không có `track`; có thì chỉ track của sự kiện |
| 1 ngôn ngữ nội dung | Không có `content_locale`; nhiều thì lựa chọn là ngôn ngữ nội dung |
| Thời lượng không bắt buộc và > 1 loại bài | Thêm gợi ý thời lượng mặc định |
| Luôn luôn | Loại bài chỉ của sự kiện; tóm tắt 2 dòng; cấu hình trường đăng ký khán giả (U067) |

**Tùy chọn**

- `anonymise=True` mà không có `instance` gây lỗi thuộc tính.
- Giá trị ẩn danh rỗng / `False` / `0` bị coi như không có.
