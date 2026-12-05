# V2-082 · `MailTemplateForm.grouped_placeholders` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/interfaces/forms/template.py` (dòng 35–49)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_082_MailTemplateForm_grouped_placeholders.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``placeholders` (từ `self.get_valid_placeholders(ignore_data=True)`)`, ``placeholder.required_context``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``placeholder.is_visible``, ``placeholder.render_sample(self.event)``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``placeholders` (từ `self.get_valid_placeholders(ignore_data=True)`)` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | Số lượng placeholder: 0 (`{}`), 1, 2 | Xét biên mạnh (OFAT) |
| ``placeholder.required_context`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `len(required_context)`: 0 (`[]`), 1 | Xét biên mạnh (OFAT) |
| ``placeholder.is_visible`` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``placeholder.render_sample(self.event)`` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-082-BB-06 | Biên | `len(placeholders)` = 0 (min, P1) | `get_valid_placeholders` trả về `{}` | `MailTemplateForm.grouped_placeholders.func(form)` | `dict(result) == {}` | Đúng như kết quả mong đợi | Pass |
| V2-082-BB-07 | Cận biên | `len(placeholders)` = 1 (min+1, P2) | 1 placeholder hiển thị (`required_context=["user"]`) | `MailTemplateForm.grouped_placeholders.func(form)` | `dict(result) == {"user": [p1]}` | Đúng như kết quả mong đợi | Pass |
| V2-082-BB-08 | Cận biên | `len(placeholders)` = 2 (nhiều phần tử cùng nhóm) | 2 placeholder hiển thị cùng `required_context=["submission"]` | `MailTemplateForm.grouped_placeholders.func(form)` | `dict(result) == {"submission": [p1, p2]}` | Đúng như kết quả mong đợi | Pass |
| V2-082-BB-09 | Biên | `len(required_context)` = 0 (`[]`, rơi vào `other`) | 1 placeholder hiển thị với `required_context=[]` | `MailTemplateForm.grouped_placeholders.func(form)` | `dict(result) == {"other": [p1]}` | Đúng như kết quả mong đợi | Pass |
| V2-082-BB-10 | Cận biên | `len(required_context)` = 1 (`["slot"]`) | 1 placeholder hiển thị với `required_context=["slot"]` | `MailTemplateForm.grouped_placeholders.func(form)` | `dict(result) == {"slot": [p1]}` | Đúng như kết quả mong đợi | Pass |
