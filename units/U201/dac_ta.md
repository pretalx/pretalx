### U201 `event_talk_urls`
`agenda/html_export.py:83-90` · hàm (generator) · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| `event.talks` | DB | danh sách slot đã công bố | rỗng; 1 bài; nhiều bài |
| `talk.public_resources` | DB | danh sách `Resource` | rỗng; có tài nguyên |
| `resource.resource` | DB | file đính kèm hoặc rỗng | rỗng (tài nguyên chỉ là liên kết); có file và có URL; có file nhưng URL rỗng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `event.talks` rỗng | Generator không sinh phần tử nào |
| Với mỗi bài | Sinh lần lượt: URL công khai của bài, URL iCal của bài, rồi URL file của từng tài nguyên công khai **có file và có URL** (theo thứ tự tài nguyên) |
| Tài nguyên không có file, hoặc file không có URL | Bỏ qua tài nguyên đó |

**Tùy chọn**
- Mục đích: liệt kê các URL cần đưa vào bản xuất HTML tĩnh của lịch.
