# V2-341 · `ComposeTeamsMail.form_valid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 600–607)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_341_ComposeTeamsMail_form_valid.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.request.POST.get("action")``, ``form` (`form.save()`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.request.POST.get("action")` | P1: `"preview"` → ủy quyền cho `super().form_valid(form)`; P2: khác `"preview"` (vd `"send"` hoặc không có khóa `"action"`) → lưu form, gắn thông báo và chuyển hướng | Không có (mọi chuỗi khác `"preview"` đều đi nhánh gửi email) | không có biên số – chỉ phân hoạch |
| `form` (`form.save()`) | P1: trả về danh sách có email đã gửi (vd 2 email); P2: trả về danh sách rỗng (`[]`) | Không có (giả định form đã qua kiểm tra hợp lệ) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-341-BB-01 | `action`: P1 | `super().form_valid` trả về `HttpResponse("preview")` | `POST={"action": "preview"}`, `form` hợp lệ | Trả về response từ `super().form_valid(form)`; không gọi `form.save()`, không gọi `messages.success` | Đúng như kết quả mong đợi | Pass |
| V2-341-BB-02 | `action`: P2 (`"send"`); `form`: P1 | `form.save()` trả về `[m1, m2]`; `get_success_url()` trả về `"/orga/mails/"` | `POST={"action": "send"}`, `form` hợp lệ | Gọi `form.save()`, gắn `messages.success` `"2 emails have been sent."`, trả về redirect tới `"/orga/mails/"` (302) | Đúng như kết quả mong đợi | Pass |
| V2-341-BB-03 | `action`: P2 (thiếu khóa `"action"`); `form`: P2 | `form.save()` trả về `[]`; `get_success_url()` trả về `"/orga/mails/"` | `POST={}`, `form` hợp lệ | Gọi `form.save()`, gắn `messages.success` `"0 emails have been sent."`, trả về redirect tới `"/orga/mails/"` (302) | Đúng như kết quả mong đợi | Pass |
