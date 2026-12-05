### U262 `TemplateFlowStep.get_context_data`
`cfp/flow/base.py:113-126` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `kwargs` | tham số | dict | có / không có sẵn các khóa `step`, `event`, `prev_url`, `next_url`, `cfp_flow` |
| các bước CfP của sự kiện | cấu hình | list bước | mỗi bước áp dụng / không áp dụng được với request |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Khóa đã có trong `kwargs` | Giữ nguyên giá trị truyền vào |
| Khóa chưa có | `step` = bước hiện tại; `event` = sự kiện; `prev_url` / `next_url` = URL bước trước / sau; `cfp_flow` = danh sách các bước áp dụng được với request |

**Tùy chọn**
- Ghi chú: URL bước trước và sau luôn được tính, kể cả khi đã truyền vào.
