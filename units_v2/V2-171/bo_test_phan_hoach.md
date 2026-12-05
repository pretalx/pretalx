# V2-171 · `delivery_text` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/render.py` (dòng 198–207)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_171_delivery_text.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``mail.event.mail_settings["signature"]``, ``mail.event``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``mail.event.mail_settings["signature"]``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `mail.event` | P1: `None` → trả về nguyên `mail.text`; P2: có đối tượng `event` → kiểm tra `mail_settings["signature"]` | không có | không có biên số – chỉ phân hoạch |
| `mail.event.mail_settings["signature"]` | P1: rỗng (`""` / `None`) → trả về nguyên `mail.text`; P2: không rỗng và `sig.strip().startswith("-- ")` là `True` → nối trực tiếp `\n{sig}`; P3: không rỗng và `sig.strip().startswith("-- ")` là `False` → nối `\n-- \n{sig}` | không có | độ dài chuỗi `signature`: 0 ký tự (`""`, Biên) vs 1 ký tự (`"a"`, Cận biên); tiền tố: `"-- "` (3 ký tự, Biên) vs `"--"` (2 ký tự, Cận biên) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-171-BB-01 | `mail.event`: P1 | Không có | `mail(text="Hello", event=None)` | `"Hello"` | Đúng như kết quả mong đợi | Pass |
| V2-171-BB-02 | `mail.event`: P2; `signature`: P1 | Không có | `mail(text="Hello", event=Event(signature=""))` | `"Hello"` | Đúng như kết quả mong đợi | Pass |
| V2-171-BB-03 | `mail.event`: P2; `signature`: P2 | Không có | `mail(text="Hello", event=Event(signature="-- \nTeam"))` | `"Hello\n-- \nTeam"` | Đúng như kết quả mong đợi | Pass |
| V2-171-BB-04 | `mail.event`: P2; `signature`: P2 (có khoảng trắng đầu) | Không có | `mail(text="Hello", event=Event(signature="  -- \nTeam"))` | `"Hello\n  -- \nTeam"` | Đúng như kết quả mong đợi | Pass |
| V2-171-BB-05 | `mail.event`: P2; `signature`: P3 | Không có | `mail(text="Hello", event=Event(signature="Best regards"))` | `"Hello\n-- \nBest regards"` | Đúng như kết quả mong đợi | Pass |
