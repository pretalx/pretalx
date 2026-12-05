### U183 `RequestRequire.validate_tag_count`
`cfp/forms.py:217-225` · phương thức tĩnh (validator) · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | list / queryset tag, hoặc `None` | số thẻ `n`; rỗng có `n` = 0 |
| `min_number` | tham số | int hoặc `None` | rỗng (không giới hạn); ≥ 1 |
| `max_number` | tham số | int hoặc `None` | rỗng (không giới hạn); ≥ 1 |

**Output**

| Điều kiện | Kết quả |
|---|---|
| (min rỗng hoặc `n ≥ min`) và (max rỗng hoặc `n ≤ max`) | Không lỗi |
| min có giá trị và `n < min`, hoặc max có giá trị và `n > max` | `ValidationError`: câu hướng dẫn số thẻ ("Please select between {min} and {max} tags.", "… exactly {n} tags.", "… at least …", "… at most …") + " You selected {n} tags." |

**Tùy chọn**
- Biên: `n = min` và `n = max` hợp lệ; `n = min - 1` và `n = max + 1` lỗi.
