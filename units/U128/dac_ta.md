### U128 `CfPFlow.__init__`
`cfp/flow/flow.py:45-65` · phương thức (khởi tạo) · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| `event.cfp.settings["flow"]` | cấu hình | dict | cấu hình tùy biến các bước |
| bước do plugin đăng ký | tín hiệu `cfp_steps` | danh sách lớp bước, hoặc exception | không có plugin; plugin trả lớp bước; plugin lỗi |

**Output** (trạng thái của đối tượng)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `self.config` là cấu hình đã chuẩn hóa. `steps_dict` chứa các bước mặc định cùng bước của plugin, sắp tăng theo độ ưu tiên, khóa là định danh bước |
| Luôn luôn | Các bước được nối thành chuỗi: mỗi bước biết bước trước và bước sau; bước đầu không có bước trước, bước cuối không có bước sau |
| Plugin trả về exception | Ghi cảnh báo, bỏ qua plugin đó, không ném lỗi |
| Hai bước trùng định danh | Bước đứng sau (ưu tiên lớn hơn) ghi đè trong `steps_dict` |
