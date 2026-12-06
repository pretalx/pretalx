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
