### U203 `RequestRequire.validate_field_length`
`cfp/forms.py:183-195` · phương thức tĩnh (validator) · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | str hoặc `None` | độ dài `n` (đếm theo `count_in`; `None` và chuỗi chỉ có khoảng trắng có `n` = 0) |
| `min_length` | tham số | int hoặc `None` | rỗng (không giới hạn); ≥ 1 |
| `max_length` | tham số | int hoặc `None` | rỗng (không giới hạn); ≥ 1 |
| `count_in` | tham số | str | `"chars"` (đếm ký tự, `\r\n` tính 1, bỏ khoảng trắng đầu cuối); `"words"` (đếm cụm có ít nhất một chữ hoặc số) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| (min rỗng hoặc `n ≥ min`) và (max rỗng hoặc `n ≤ max`) | Không lỗi |
| min có giá trị và `n < min` | `ValidationError`: câu hướng dẫn (U182) + " You wrote {n} characters." (hoặc "… words.") |
| max có giá trị và `n > max` | `ValidationError`, cùng dạng thông báo |
| Vi phạm giới hạn và `count_in` không phải `"chars"`/`"words"` | `KeyError` |

**Tùy chọn**
- Biên: `n = min` và `n = max` hợp lệ; `n = min - 1` và `n = max + 1` lỗi.
- Ghi chú: không kiểm tra `min ≤ max`; nếu `min > max` thì mọi giá trị đều lỗi.
