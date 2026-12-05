### U173 `UserEventPreferences._retrieve_parent`
`person/models/preferences.py:46-71` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `path` | tham số | str dạng `a.b.c` | 1 cấp; nhiều cấp |
| `create` | tham số | bool | True; False (mặc định) |
| khóa trung gian trong `preferences` | self | — | là dict; tồn tại nhưng không phải dict; không tồn tại |

**Output**: `(dict cha, khóa cuối)`

| Điều kiện | Kết quả |
|---|---|
| Mọi khóa trung gian là dict | `(dict cha, khóa cuối)` |
| Gặp khóa không phải dict, `create` | `TypeError` "Key '<đường dẫn>' is a leaf node; cannot assign new keys" |
| Gặp khóa không phải dict, không `create` | `(None, khóa cuối)` |
| Gặp khóa không tồn tại, `create` | Tạo dict rỗng và đi tiếp |
| Gặp khóa không tồn tại, không `create` | `(None, khóa cuối)` |
