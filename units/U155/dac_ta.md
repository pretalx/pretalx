### U155 `ChoiceFilter._grouped_choices`
`common/tables/filters.py:311-321` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.choices` | self | list lựa chọn `(value, label, group)` | rỗng; không nhóm; cùng nhóm liền nhau; cùng nhóm không liền nhau |

**Output**: list

| Điều kiện | Kết quả |
|---|---|
| Không có lựa chọn | `[]` |
| Lựa chọn không có nhóm | Phần tử `(value, label)` |
| Có nhóm, trùng nhóm của phần tử ngay trước | Thêm `(value, label)` vào nhóm đó |
| Có nhóm, khác nhóm trước hoặc là phần tử đầu | Phần tử mới `(tên nhóm, [(value, label)])` |
