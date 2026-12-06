### V2-141 `ProfileStep.set_data`
`cfp/flow/steps.py:427-438` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `data` | tham số | dict dữ liệu form | — |
| `self.request` | self | request hoặc không có | không có; có, phương thức GET; có, POST |
| `POST["avatar_action"]` | request | str | không có / rỗng; `"keep"`; giá trị khác (`upload`, `remove`, `select_<n>`) |

**Output** (session CfP)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `data` được lưu vào session như bước thông thường |
| Request là POST và `avatar_action` khác rỗng, khác `"keep"` | Lưu thêm `avatar_action` vào dữ liệu của bước trong session |
| Còn lại | Không lưu `avatar_action` |
