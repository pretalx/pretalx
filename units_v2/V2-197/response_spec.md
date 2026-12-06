# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-197` (`CfP.copy_data_from`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/models/cfp.py`

Dưới đây là đặc tả Input / Output của unit `CfP.copy_data_from` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-197 `CfP.copy_data_from`
`submission/models/cfp.py:145-161` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `other_cfp` | tham số | `CfP` (object) | đối tượng nguồn có các thuộc tính `headline`, `text`, `opening`, `deadline`, `settings`, `fields`; hoặc thiếu thuộc tính cần sao chép |
| `skip_attributes` | tham số | `Iterable[str] \| None` | `None` / rỗng; chứa một phần trong 6 thuộc tính clonable; chứa đủ cả 6 thuộc tính; chứa tên không nằm trong 6 thuộc tính |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `skip_attributes` là `None` hoặc rỗng | Sao chép đủ 6 thuộc tính từ `other_cfp` sang `self`, gọi `self.save()`, trả về `None` |
| `skip_attributes` chứa một phần thuộc tính clonable | Chỉ sao chép các thuộc tính không nằm trong `skip_attributes`, giữ nguyên các thuộc tính bị bỏ qua, gọi `self.save()` |
| `skip_attributes` chứa cả 6 thuộc tính clonable | Không sao chép thuộc tính nào, vẫn gọi `self.save()` |
| `other_cfp` thiếu thuộc tính cần sao chép | Ném `AttributeError` |
