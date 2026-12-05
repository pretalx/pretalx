### U048 `build_changelog`
`schedule/domain/changelog.py:11-62` · hàm · CC 15

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| `limit` | tham số | int hoặc `None` | `None` / 0; ≥ 1 (nhỏ hơn / bằng / lớn hơn số lịch) |
| lịch đã phát hành | DB | list | rỗng; có |

**Output**: list lịch (mới nhất trước)

| Điều kiện | Kết quả |
|---|---|
| Không có lịch phát hành | `[]` |
| Có `limit` | Tối đa `limit` lịch |
| Không | Tất cả lịch |
| — Mỗi lịch | Có lịch trước đó (lịch kế tiếp trong danh sách, kể cả lịch thứ `limit + 1`; lịch cuối cùng thì `None`) và danh sách slot hiển thị có phòng, giờ, bài (kèm phòng, bài) |
