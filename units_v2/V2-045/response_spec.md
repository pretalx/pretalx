# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-045` (`CfPFlow.update_field_config`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/cfp/flow/flow.py`

Dưới đây là đặc tả Input / Output của unit `CfPFlow.update_field_config` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-045 `CfPFlow.update_field_config`
`cfp/flow/flow.py:149-168` · phương thức · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `step_id` | tham số | str | bước đã có trong cấu hình; bước chưa có |
| `field_key` | tham số | str | trường đã có cấu hình trong bước; chưa có |
| `label` | tham số | str hoặc `None` | rỗng; có giá trị |
| `help_text` | tham số | str hoặc `None` | rỗng; có giá trị |
| `self.config` | self | dict cấu hình flow | — |

**Output** (cấu hình được lưu lại)

| Điều kiện | Kết quả |
|---|---|
| Bước chưa có trong cấu hình | Tạo cấu hình rỗng cho bước đó trước khi xử lý |
| Trường đã có cấu hình | Ghi `label` nếu `label` khác rỗng; ghi `help_text` nếu `help_text` khác rỗng; giá trị rỗng giữ nguyên giá trị cũ |
| Trường chưa có cấu hình | Thêm vào cuối danh sách trường của bước một mục `{"key": field_key}`, kèm `label` / `help_text` nếu khác rỗng |
| Luôn luôn | Cấu hình mới được lưu vào cài đặt CfP của sự kiện |

**Tùy chọn**
- Ghi chú: hàm chỉ sao chép nông cấu hình, nên các dict lồng bên trong của `self.config` cũng bị sửa theo.
