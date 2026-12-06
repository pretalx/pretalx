# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-097` (`AccessCodeSendForm.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/interfaces/forms/access_code.py`

Dưới đây là đặc tả Input / Output của unit `AccessCodeSendForm.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-097 `AccessCodeSendForm.__init__`
`submission/interfaces/forms/access_code.py:58-116` · hàm khởi tạo (`__init__`) · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `instance.tracks.all()` | thuộc tính tham số `instance` | Iterable[Track] | rỗng (`[]`); 1 track; ≥2 tracks |
| `instance.submission_types.all()` | thuộc tính tham số `instance` | Iterable[SubmissionType] | rỗng (`[]`); 1 loại bài; ≥2 loại bài |
| `instance.valid_until` | thuộc tính tham số `instance` | datetime \| None | `None` (không giới hạn thời gian); đối tượng `datetime` |
| `instance.event.name`, `instance.urls.cfp_url` | thuộc tính tham số `instance` | str | tên sự kiện và URL dùng mã truy cập |
| `user` | tham số từ khóa | User | người gửi lời mời truyền vào `get_mail_context` |
| `kwargs["initial"]` | tham số `**kwargs` | dict \| không truyền | không truyền (mặc định `{}`); có sẵn khóa khác (được giữ lại cùng `subject`, `text`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `tracks` không rỗng | Nối câu liệt kê tên track (phân cách bởi `", "`) vào `text_template` |
| `submission_types` không rỗng | Nối câu liệt kê tên loại bài (phân cách bởi `", "`) vào `text_template` |
| Cả `tracks` và `submission_types` đều rỗng | Nối câu chung `"It will allow you to submit a proposal to our CfP."` vào `text_template` |
| `instance.valid_until` khác `None` | Nối câu hạn sử dụng định dạng `YYYY-MM-DD HH:MM` vào `text_template` |
| Mọi trường hợp | Tạo `context = get_mail_context(...)`, đặt `initial["subject"] = truncate_subject(subject)`, `initial["text"] = format_map(text_template, context)`, rồi gọi `super().__init__(*args, **kwargs)` |
