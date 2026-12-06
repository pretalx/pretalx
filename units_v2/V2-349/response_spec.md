# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-349` (`SpeakerPasswordReset.get_object`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/speaker.py`

Dưới đây là đặc tả Input / Output của unit `SpeakerPasswordReset.get_object` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-349 `SpeakerPasswordReset.get_object`
`orga/views/speaker.py:243-247` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `super().get_object()` | phương thức lớp cha (`SpeakerViewMixin.get_object`) | `SpeakerProfile` | đối tượng speaker có `speaker.user` tồn tại (truthy) hoặc `None` (falsy) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `speaker.user` là `None` / falsy | Ném ngoại lệ `Http404` |
| `speaker.user` tồn tại (truthy) | Trả về đúng đối tượng `speaker` |
