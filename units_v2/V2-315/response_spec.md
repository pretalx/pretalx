# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-315` (`SpeakerTable.render_speaker_type`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/tables/speaker.py`

Dưới đây là đặc tả Input / Output của unit `SpeakerTable.render_speaker_type` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-315 `SpeakerTable.render_speaker_type`
`orga/tables/speaker.py:318-321` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `record.is_managed` | DB | bool | True; False |

**Output**

| Điều kiện | Kết quả |
|---|---|
| True | "Managed" |
| False | "Self-managed" |
