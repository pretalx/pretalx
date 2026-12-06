# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-133` (`SubmissionSerializer.get_resources`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/serializers/submission.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionSerializer.get_resources` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-133 `SubmissionSerializer.get_resources`
`api/serializers/submission.py:279-289` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `obj.resources` | DB | list `Resource` | rỗng; có tài nguyên có URL; tài nguyên không có URL; công khai; nội bộ |
| `resource.link` | DB | str hoặc rỗng | dùng để sắp xếp |
| `context["public_resources"]` | self (context) | bool, mặc định True | True; False |
| tham số `expand` có `resources` | request | — | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Tài nguyên không có URL | Luôn bị loại |
| `public_resources` = True | Chỉ giữ tài nguyên công khai |
| Luôn luôn | Sắp tăng dần theo `link` (rỗng coi là `""`, đứng đầu) |
| Không mở rộng `resources` | Danh sách pk |
| Có mở rộng `resources` | Dữ liệu serialize |
