### V2-231 `SubmissionsEditView.signup_capacity`
`cfp/views/user.py:515-518` · thuộc tính (`@context`, `@cached_property`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.signup_enabled` | thuộc tính `self` | bool | `False` (tắt đăng ký); `True` (bật đăng ký) |
| `self.object.effective_signup_capacity` | thuộc tính `self.object` | int \| None | số nguyên dương (giới hạn chỗ), `0`, hoặc `None` (không giới hạn) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.signup_enabled` là `False` (falsy) | Trả về `None` (không truy cập `self.object`) |
| `self.signup_enabled` là `True` (truthy) | Trả về đúng giá trị `self.object.effective_signup_capacity` |
