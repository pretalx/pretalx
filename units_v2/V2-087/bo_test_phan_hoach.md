# V2-087 · `ComposeMailBaseView.get_form_kwargs` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 461–481)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_087_ComposeMailBaseView_get_form_kwargs.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.form_class.base_fields` & khóa khớp trong `self.request.GET``, ``"template"` trong `self.request.GET` & kết quả `MailTemplate``, ``get_send_mail_exceptions(self.request)``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.form_class.base_fields` & khóa khớp trong `self.request.GET``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `"template"` trong `self.request.GET` & kết quả `MailTemplate` | P1: Không có `"template"`; P2: Có `"template"` và tìm thấy `MailTemplate` → nạp 4 trường vào `initial`; P3: Có `"template"` nhưng không tìm thấy (`None`) → không nạp | không có | không có biên số |
| `self.form_class.base_fields` & khóa khớp trong `self.request.GET` | P1: `base_fields` rỗng `{}`; P2: Có trường trong `base_fields` khớp `GET` → gán/ghi đè `initial[key]`; P3: Có trường trong `base_fields` nhưng không có trong `GET` → bỏ qua | không có | `len(base_fields)`: 0, 1, 2 |
| `get_send_mail_exceptions(self.request)` | P1: Rỗng `[]` → `may_skip_queue=True`; P2: Có lỗi (vd `["err"]`) → `may_skip_queue=False` | không có | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-087-BB-01 | `template`: P1; `base_fields`: P3; `errors`: P1 | `GET={}`, `base_fields={"subject": None}`, `errors=[]` | `view.get_form_kwargs()` | `kwargs["event"] is event`, `kwargs["initial"] == {}`, `kwargs["may_skip_queue"] is True` | Đúng như kết quả mong đợi | Pass |
| V2-087-BB-02 | `template`: P2 (tìm thấy); `base_fields`: P2 (ghi đè `subject`); `errors`: P2 | `GET={"template": "5", "subject": "Override"}`, `template` có `subject="Orig"`, `text="Body"`, `reply_to="r@x.com"`, `bcc="b@x.com"`, `errors=["err"]` | `view.get_form_kwargs()` | `initial == {"subject": "Override", "text": "Body", "reply_to": "r@x.com", "bcc": "b@x.com"}`, `may_skip_queue is False` | Đúng như kết quả mong đợi | Pass |
| V2-087-BB-03 | `template`: P3 (không tìm thấy); `base_fields`: P3; `errors`: P1 | `GET={"template": "999"}`, ORM trả về `None`, `base_fields={"subject": None}`, `errors=[]` | `view.get_form_kwargs()` | `initial == {}`, `may_skip_queue is True` | Đúng như kết quả mong đợi | Pass |
| V2-087-BB-04 | `template`: P1; `base_fields`: P1 (rỗng); `errors`: P1 | `GET={"subject": "Ignored"}`, `base_fields={}`, `errors=[]` | `view.get_form_kwargs()` | `initial == {}` (khóa ngoài `base_fields` không được nạp), `may_skip_queue is True` | Đúng như kết quả mong đợi | Pass |
