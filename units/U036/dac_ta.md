### U036 `ReviewTable._load_all_scores`
`orga/tables/submission.py:770-817` · phương thức · CC 17

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| bài trong bảng | self | list | rỗng; có |
| hạng mục độc lập | self | list | — |
| review và điểm | DB | — | điểm thuộc / không thuộc hạng mục độc lập |
| `self.can_see_all_reviews` | self | bool | True; False |
| `self.aggregate_method` | self | str | `median`; khác |
| `self.request_user` | self | `User` | — |

**Output** (`self._scores_cache`: id bài → (id hạng mục → điểm))

| Điều kiện | Kết quả |
|---|---|
| Không có bài | `{}` |
| Xem mọi review | Với mỗi bài và hạng mục độc lập: trung vị (`median`) hoặc trung bình (khác) của mọi điểm, làm tròn 1 chữ số |
| Không xem mọi review | Chỉ điểm hạng mục độc lập trong review của chính người xem |
