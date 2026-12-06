# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-092` (`merged_speaker_availabilities`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/schedule/domain/availability.py`

Dưới đây là đặc tả Input / Output của unit `merged_speaker_availabilities` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-092 `merged_speaker_availabilities`
`schedule/domain/availability.py:24-53` · hàm · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `schedule` | tham số | `Schedule` | — |
| slot có bài | DB | list | rỗng; có |
| số diễn giả của bài có lịch rảnh | DB | int | 0; 1; ≥ 2 |

**Output**: dict `{id slot: [Availability]}`

| Điều kiện | Kết quả |
|---|---|
| Không diễn giả nào có lịch rảnh | `[]` |
| Một diễn giả có lịch rảnh | Hợp các khoảng rảnh của người đó |
| Nhiều diễn giả có lịch rảnh | Giao các khoảng rảnh của họ |
