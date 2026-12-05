# V2-303 · `queued_mail_filters` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/interfaces/filters.py` (dòng 58–79)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_303_queued_mail_filters.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``context` (`context.get("sent")`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `context` (`context.get("sent")`) | P1: thiếu khóa `"sent"` hoặc `context["sent"]` falsy (`False`, `None`) → bao gồm cả `MailStatusFilter`; P2: `context["sent"]` truthy (`True`) → bỏ qua `MailStatusFilter` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-303-BB-01 | `context`: P1 (thiếu `"sent"`) | không có | `queued_mail_filters({})` | Trả về list 3 bộ lọc: `[SearchFilter, MailStatusFilter, MailTrackFilter]` với tham số chuẩn | Đúng như kết quả mong đợi | Pass |
| V2-303-BB-02 | `context`: P1 (`sent=False`) | không có | `queued_mail_filters({"sent": False})` | Trả về list 3 bộ lọc: `[SearchFilter, MailStatusFilter, MailTrackFilter]` | Đúng như kết quả mong đợi | Pass |
| V2-303-BB-03 | `context`: P2 (`sent=True`) | không có | `queued_mail_filters({"sent": True})` | Trả về list 2 bộ lọc: `[SearchFilter, MailTrackFilter]` (không có `MailStatusFilter`) | Đúng như kết quả mong đợi | Pass |
