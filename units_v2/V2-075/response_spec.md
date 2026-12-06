# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-075` (`GenerateCode.save`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/models/mixins.py`

Dưới đây là đặc tả Input / Output của unit `GenerateCode.save` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-075 `GenerateCode.save`
`common/models/mixins.py:358-377` · phương thức · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `getattr(self, self.code_property, None)` | thuộc tính `self` | str \| None | đã có mã (chuỗi khác rỗng); chưa có mã (`None` hoặc `""`) |
| `kwargs["update_fields"]` | tham số `**kwargs` | Iterable[str] \| không truyền | không có khóa `"update_fields"`; có `"update_fields"` (rỗng hoặc chứa tên trường) |
| Số lần `super().save()` ném `IntegrityError` liên tiếp | trạng thái CSDL / lớp cha | int | `0` (thành công ngay lần 1); `1`–`2` (thử lại và thành công ở lần 2–3); `>= 3` (thất bại cả 3 lần thử) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `getattr(self, self.code_property, None)` truthy | Gọi trực tiếp `super().save(*args, **kwargs)` và trả về kết quả (không gọi `assign_code()`, không sửa `update_fields`) |
| Chưa có mã, không có `update_fields`, `super().save()` thành công trong tối đa 3 lần thử | Gọi `assign_code()`, bọc `transaction.atomic()`, trả về kết quả `super().save(*args, **kwargs)` |
| Chưa có mã, có `update_fields`, `super().save()` thành công | Bổ sung `self.code_property` vào tập `kwargs["update_fields"]` rồi lưu và trả về kết quả |
| Chưa có mã, `IntegrityError` ở lần 1 hoặc 2 (`attempt < 2`) | Reset `setattr(self, self.code_property, None)` và thử lại ở vòng kế tiếp |
| Chưa có mã, `IntegrityError` ở cả 3 lần thử (`attempt == 2`) | Ném lại `IntegrityError` |
