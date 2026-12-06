# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-039` (`SpeakerMergeForm.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/interfaces/forms/profile.py`

Dưới đây là đặc tả Input / Output của unit `SpeakerMergeForm.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-039 `SpeakerMergeForm.__init__`
`person/interfaces/forms/profile.py:250-316` · phương thức · V(G) 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `merged`, `survivor` | tham số | `SpeakerProfile` | — |
| giá trị các trường hồ sơ | DB | — | rỗng / có ở mỗi bên; `locale` có / không có tên hiển thị |
| ảnh đại diện | DB | — | có ở ít nhất một bên; không bên nào |
| lịch rảnh | DB | list | có ở ít nhất một bên; không bên nào |
| câu hỏi diễn giả đang hoạt động và câu trả lời | DB | — | có ở ít nhất một bên; không bên nào |

**Output**: `self.items` (danh sách mục so sánh)

| Điều kiện | Kết quả |
|---|---|
| Mỗi trường hồ sơ gộp được | Một mục (luôn có); giá trị rỗng thành `""`; ngôn ngữ hiện bằng tên; tiểu sử kiểu `markdown`, còn lại `text` |
| Có ảnh ở ít nhất một bên | Mục `picture` |
| Có lịch rảnh ở ít nhất một bên | Mục `availability` |
| Mỗi câu hỏi có câu trả lời ở ít nhất một bên | Mục `question_<id>` (bên thiếu là `""`) |
| Câu hỏi không có câu trả lời ở cả hai | Không có mục |
