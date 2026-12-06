# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-055` (`FileCleanupMixin.save`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/models/mixins.py`

Dưới đây là đặc tả Input / Output của unit `FileCleanupMixin.save` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-055 `FileCleanupMixin.save`
`common/models/mixins.py:221-243` · phương thức · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `kwargs["update_fields"]` | tham số | `Iterable[str] \| None` | `None` / rỗng; danh sách không giao với `self._file_fields`; danh sách có giao với `self._file_fields` |
| `self._state.adding` | trạng thái `self` | `bool` | `True` (đang tạo mới), `False` (đang cập nhật) |
| `self._file_fields` | trạng thái `self` | `Sequence[str]` | rỗng, 1 trường, hoặc nhiều trường file |
| `self.__class__.objects.get(pk=self.pk)` | trạng thái CSDL | `Model \| ObjectDoesNotExist` | bản ghi cũ trước khi lưu (có/không có giá trị file cũ) hoặc ném `ObjectDoesNotExist` |
| Giá trị file mới trên `self` | trạng thái `self` | `FieldFile \| None` | `None`/rỗng; cùng `.path` với file cũ; khác `.path` với file cũ |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self._state.adding` là `True`, hoặc `update_fields` không rỗng và không giao với `self._file_fields` | Gọi trực tiếp `super().save(*args, **kwargs)`, không truy vấn bản ghi cũ và không lên lịch dọn file |
| Bản ghi cũ không tồn tại (`ObjectDoesNotExist`) | Gọi trực tiếp `super().save(*args, **kwargs)` và trả về kết quả |
| Bản ghi cũ tồn tại | Gọi `super().save(*args, **kwargs)`; với mỗi trường trong `_file_fields` mà có cả `old_value`, `new_value` và `old_value.path != new_value.path`, gọi `self._schedule_file_cleanup(field=field, path=old_value.path)`; trả về kết quả từ `super().save` |
