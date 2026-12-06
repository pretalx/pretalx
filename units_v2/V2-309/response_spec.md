# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-309` (`RemoveSpeakerForm.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/forms/submission.py`

Dưới đây là đặc tả Input / Output của unit `RemoveSpeakerForm.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-309 `RemoveSpeakerForm.__init__`
`orga/forms/submission.py:45-48` · phương thức (khởi tạo) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `can_delete_profile` | tham số | bool | True; False (mặc định) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| False | Form không có trường `delete_profile` |
| True | Form giữ trường `delete_profile` |
