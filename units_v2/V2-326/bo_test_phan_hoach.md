# V2-326 · `RecoverView.form_valid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/auth.py` (dòng 138–144)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_326_RecoverView_form_valid.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `self.kwargs.get("token")`, `form.cleaned_data["password"]`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.kwargs.get("token") | P1: token hợp lệ (`change_password_after_reset` trả về `True`) → `messages.success` + `super().form_valid(form)` | P2: token không hợp lệ / hết hạn / thiếu (`None`) (`change_password_after_reset` trả về `False`) → trả về `self.token_invalid()` | không có biên số – chỉ phân hoạch |
| form.cleaned_data["password"] | P1: chuỗi mật khẩu mới hợp lệ truyền vào `change_password_after_reset` | không có phân hoạch lỗi tại unit này (đã qua form validation) | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-326-BB-01 | token: P1; password: P1 | `self.kwargs = {"token": "valid-tok"}`; stub `change_password_after_reset -> True`; stub `super().form_valid -> resp` | `view.form_valid(form(password="NewPass123"))` | Gọi `change_password_after_reset("valid-tok", "NewPass123")`, gọi `messages.success(request, phrases.cfp.auth_reset_success)`, trả về `resp` | Đúng như kết quả mong đợi | Pass |
| V2-326-BB-02 | token: P2 (invalid); password: P1 | `self.kwargs = {"token": "bad-tok"}`; stub `change_password_after_reset -> False` | `view.form_valid(form(password="NewPass123"))` | Trả về `self.token_invalid()`, không gọi `messages.success` và không gọi `super().form_valid` | Đúng như kết quả mong đợi | Pass |
| V2-326-BB-03 | token: P2 (missing); password: P1 | `self.kwargs = {}`; stub `change_password_after_reset -> False` | `view.form_valid(form(password="NewPass123"))` | Gọi `change_password_after_reset(None, "NewPass123")` và trả về `self.token_invalid()` | Đúng như kết quả mong đợi | Pass |
