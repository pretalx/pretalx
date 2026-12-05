### U015 `nav_typeahead`
`orga/views/typeahead.py:83-224` · hàm view · CC 22

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `query` | request (GET) | str | rỗng; 1–2 ký tự; ≥ 3 ký tự; có ký tự cần escape JSON (`"`, `\`) |
| `organiser` | request (GET) | id hoặc thiếu | thiếu; tổ chức người dùng thuộc về; khác |
| `page` | request (GET) | str số nguyên | thiếu (1); số nguyên ≥ 1; ≤ 0; không phải số (về 1) |
| người dùng | request | `User` | email / tên chứa `query` hay không; là quản trị viên hay không; có quyền sửa bài ở sự kiện nào không |
| dữ liệu | DB | — | số kết quả quanh mốc `offset + 20` |

**Output**: `JsonResponse`

| Điều kiện | Kết quả |
|---|---|
| `query` rỗng | `{"results": ≤ 5 sự kiện mới nhất, "has_more_events": (có > 5), "pagination": {"more": false}}` |
| Còn lại | `{"results": [...], "pagination": {"more": tổng ≥ offset + 20}}` |
| — Thứ tự nhóm | Người dùng hiện tại (nếu email / tên chứa `query`), tổ chức, sự kiện, bài, tài khoản (quản trị), diễn giả; mỗi nhóm một trang 20 mục theo `page` |
| — Tổ chức | Tổ chức người dùng thuộc về, tên / slug chứa `query` (hoặc đúng `organiser` khi người dùng khớp) |
| — Sự kiện | Sự kiện người dùng có quyền, khớp tên / slug / tên miền / tổ chức |
| — Bài, diễn giả | Chỉ khi `query` ≥ 3 ký tự; bài chỉ ở sự kiện người dùng được sửa bài; diễn giả phải có bài |
| — Tài khoản | Chỉ khi người dùng là quản trị viên |
| — Người dùng khớp và có `organiser` hợp lệ | Tổ chức đó đứng ở vị trí thứ hai |
| — Mục khớp chính xác | Đứng trước các mục khác; khóa `exact` bị xóa khỏi kết quả |

**Tùy chọn**

- Biên phân trang: tổng đúng bằng `offset + 20` vẫn cho `more = true`.
- `page ≤ 0` cho offset âm, kết quả cắt lát không đúng trang (mã không chặn).
