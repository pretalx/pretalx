# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-114` (`custom_domain_points_to_site`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/validators/event.py`

Dưới đây là đặc tả Input / Output của unit `custom_domain_points_to_site` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-114 `custom_domain_points_to_site`
`event/validators/event.py:114-146` · hàm · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | str (URL `https://…`) | rỗng; có |
| `SITE_HOST` | cấu hình | str | rỗng; có |
| `custom_resolution` | tham số | (tên chuẩn, tập IP) hoặc `None` | `None` (tự phân giải, có thể lỗi); có |
| phân giải DNS của `SITE_HOST` | mạng | — | thành công; lỗi |

**Output**: `True` = không cần cảnh báo

| Điều kiện | Kết quả |
|---|---|
| `value` rỗng hoặc `SITE_HOST` rỗng | `True` |
| Không phân giải được tên miền riêng | `True` |
| Không phân giải được `SITE_HOST` | Ghi log cảnh báo; `True` |
| Cùng tên chuẩn (CNAME) hoặc có IP chung | `True` |
| Còn lại | `False` |
