# V2-087 · `ComposeMailBaseView.get_form_kwargs` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 461–481)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_087_ComposeMailBaseView_get_form_kwargs.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.form_class.base_fields` & khóa khớp trong `self.request.GET``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``"template"` trong `self.request.GET` & kết quả `MailTemplate``, ``get_send_mail_exceptions(self.request)``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.form_class.base_fields` & khóa khớp trong `self.request.GET`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `len(base_fields)`: 0, 1, 2 | Xét biên mạnh (OFAT) |
| ``"template"` trong `self.request.GET` & kết quả `MailTemplate`` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``get_send_mail_exceptions(self.request)`` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-087-BB-05 | Biên | `len(base_fields)` = 0 (min, P1) | `base_fields={}`, `GET={"subject": "Hi"}` | `view.get_form_kwargs()` | `kwargs["initial"] == {}` | Đúng như kết quả mong đợi | Pass |
| V2-087-BB-06 | Cận biên | `len(base_fields)` = 1 (min+1, P2) | `base_fields={"subject": None}`, `GET={"subject": "Hi"}` | `view.get_form_kwargs()` | `kwargs["initial"] == {"subject": "Hi"}` | Đúng như kết quả mong đợi | Pass |
| V2-087-BB-07 | Cận biên | `len(base_fields)` = 2 (nhiều trường, 1 khớp 1 không) | `base_fields={"subject": None, "text": None}`, `GET={"subject": "Hi"}` | `view.get_form_kwargs()` | `kwargs["initial"] == {"subject": "Hi"}` | Đúng như kết quả mong đợi | Pass |
