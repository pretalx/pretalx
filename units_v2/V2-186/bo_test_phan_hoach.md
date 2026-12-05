# V2-186 · `SpeakerInviteForm.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 233–244)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_186_SpeakerInviteForm_clean.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``data["subject"]` (từ `super().clean()`)`, ``data["text"]` (từ `super().clean()`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``data["subject"]` (từ `super().clean()`)`, ``data["text"]` (từ `super().clean()`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `data["subject"]` (từ `super().clean()`) | P1: chuỗi không rỗng hợp lệ → gọi `validate_invitation_text(..., require_invitation_link=False)`; P2: rỗng `""` / `None` / vắng mặt → bỏ qua | P3: chuỗi không hợp lệ → `validate_invitation_text` ném `forms.ValidationError` → gọi `self.add_error("subject", exc)` | độ dài `subject`: `0` (`""`, bỏ qua) vs `1` (`"a"`, gọi kiểm tra) |
| `data["text"]` (từ `super().clean()`) | P1: chuỗi không rỗng hợp lệ → gọi `validate_invitation_text(..., require_invitation_link=True)`; P2: rỗng `""` / `None` / vắng mặt → bỏ qua | P3: chuỗi không hợp lệ → `validate_invitation_text` ném `forms.ValidationError` → gọi `self.add_error("text", exc)` | độ dài `text`: `0` (`""`, bỏ qua) vs `1` (`"a"`, gọi kiểm tra) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-186-BB-01 | `data["subject"]`: P1; `data["text"]`: P1 | `super().clean()` trả về `{"subject": "Hello {name}", "text": "Join {url}"}`; `validate_invitation_text` không lỗi | `SpeakerInviteForm.clean(form)` | Gọi `validate_invitation_text` cho `"subject"` (`require_invitation_link=False`) và `"text"` (`require_invitation_link=True`), không gọi `add_error`, trả về `data` | Đúng như kết quả mong đợi | Pass |
| V2-186-BB-02 | `data["subject"]`: P2; `data["text"]`: P2 | `super().clean()` trả về `{"subject": "", "text": None}` | `SpeakerInviteForm.clean(form)` | Không gọi `validate_invitation_text`, không gọi `add_error`, trả về `data` | Đúng như kết quả mong đợi | Pass |
| V2-186-BB-03 | `data["subject"]`: P3; `data["text"]`: P1 | `super().clean()` trả về `{"subject": "Bad {x}", "text": "Join {url}"}`; `validate_invitation_text` ném `ValidationError` cho `"subject"` | `SpeakerInviteForm.clean(form)` | Gọi `add_error("subject", exc)` đúng 1 lần, vẫn kiểm tra `"text"`, trả về `data` | Đúng như kết quả mong đợi | Pass |
| V2-186-BB-04 | `data["subject"]`: P1; `data["text"]`: P3 | `super().clean()` trả về `{"subject": "Hello", "text": "Missing link"}`; `validate_invitation_text` ném `ValidationError` cho `"text"` | `SpeakerInviteForm.clean(form)` | Gọi `add_error("text", exc)` đúng 1 lần, trả về `data` | Đúng như kết quả mong đợi | Pass |
| V2-186-BB-05 | `data["subject"]`: P3; `data["text"]`: P3 | `super().clean()` trả về `{"subject": "Bad1", "text": "Bad2"}`; cả hai đều ném `ValidationError` | `SpeakerInviteForm.clean(form)` | Gọi `add_error` cho cả `"subject"` và `"text"`, trả về `data` | Đúng như kết quả mong đợi | Pass |
