# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-017` (`HierarkeyMixin.save`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/forms/mixins.py`

Dưới đây là đặc tả Input / Output của unit `HierarkeyMixin.save` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-017 `HierarkeyMixin.save`
`common/forms/mixins.py:113-147` · phương thức · V(G) 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `Meta.hierarkey_fields` | self | list tên cài đặt | — |
| giá trị đã làm sạch của mỗi cài đặt | self | — | file mới tải lên; file đã lưu (không đổi); rỗng ở trường file; `None`; giá trị thường bằng / khác giá trị đang lưu |
| file cũ của cài đặt | DB / storage | file hoặc không có | có; không; xóa file lỗi `OSError` |

**Output** (cài đặt của sự kiện và file trong storage)

| Điều kiện | Kết quả |
|---|---|
| File mới tải lên | Xóa file cũ nếu có; lưu file mới với tên mới; ghi cài đặt trỏ tới file mới |
| File đã lưu, không đổi | Không thay đổi |
| Trường file và giá trị rỗng | Xóa file cũ nếu có; xóa cài đặt |
| Giá trị `None` | Xóa cài đặt |
| Giá trị khác giá trị đang lưu | Ghi giá trị mới |
| Giá trị bằng giá trị đang lưu | Không ghi |
| Xóa file cũ bị lỗi | Ghi log lỗi, tiếp tục xử lý |
