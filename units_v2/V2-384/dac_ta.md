### V2-384 `ReviewScoreCategoryForm.get_label_fields`
`submission/interfaces/forms/review.py:181-184` · phương thức (generator) · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.label_fields` | thuộc tính `self` | `list[dict]` | rỗng `[]`; danh sách các dict có khóa `"score"` (đối tượng có thuộc tính `.id`) |
| `self[key]` | toán tử truy cập trường của `self` | `BoundField` | tồn tại đủ cặp khóa `f"value_{score_id}"` và `f"label_{score_id}"`; hoặc thiếu khóa (gây `KeyError`) |

**Output**: `Iterator[tuple[BoundField, BoundField]]`

| Điều kiện | Kết quả |
|---|---|
| `self.label_fields` rỗng | Generator không sinh phần tử nào (`list(...) == []`) |
| `self.label_fields` có ≥ 1 phần tử và `self` có đủ khóa tương ứng | Lần lượt `yield` cặp `(self[f"value_{score_id}"], self[f"label_{score_id}"])` theo đúng thứ tự trong `self.label_fields` |
| Thiếu khóa `f"value_{score_id}"` hoặc `f"label_{score_id}"` trong `self` | Ném `KeyError` khi tiêu thụ generator |
