### U194 `update_review_phase`
`submission/domain/review.py:94-112` · hàm · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| giai đoạn đang hoạt động | DB | `ReviewPhase` hoặc `None` | không có; còn trong thời hạn; ngoài thời hạn |
| các giai đoạn của sự kiện | DB | list | có / không có giai đoạn trong thời hạn |
| thời điểm hiện tại | hệ thống | datetime | — |

**Output**: `ReviewPhase` hoặc `None`

| Điều kiện | Kết quả |
|---|---|
| Giai đoạn đang hoạt động còn hạn | Giai đoạn đó, không đổi gì |
| Giai đoạn đang hoạt động hết hạn | Tắt giai đoạn đó, rồi xét tiếp |
| Có giai đoạn đầu tiên trong thời hạn | Kích hoạt và trả giai đoạn đó |
| Không có | `None` |
