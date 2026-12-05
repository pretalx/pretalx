# V2-193 · `search_speakers` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 81–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_193_search_speakers.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``query``, ``prefix``, ``include_email``, ``or_q``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `query` | P1: chuỗi không rỗng (VD `"alice"`); P2: chuỗi rỗng `""` | không có | không có biên số – chỉ phân hoạch |
| `prefix` | P1: chuỗi rỗng `""` (mặc định); P2: chuỗi tiền tố quan hệ (VD `"speakers__"`) | không có | không có biên số – chỉ phân hoạch |
| `include_email` | P1: `True` (tìm theo tên và email); P2: `False` (chỉ tìm theo tên) | không có | không có biên số (kiểu bool) |
| `or_q` | P1: `None` (khởi tạo `Q()` rỗng); P2: biểu thức `Q(...)` không rỗng | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-193-BB-01 | query: P1; prefix: P1; include_email: P1; or_q: P1 | stub `speaker_name_expression`, `speaker_email_expression`, `qs` | `search_speakers(qs, "alice")` | Gọi `qs.alias(search_speaker_name=..., search_speaker_email=...)` và `filter(Q(search_speaker_name__icontains="alice") \| Q(search_speaker_email__icontains="alice"))` | Đúng như kết quả mong đợi | Pass |
| V2-193-BB-02 | query: P1; prefix: P1; include_email: P2; or_q: P1 | stub `speaker_name_expression`, `qs` | `search_speakers(qs, "bob", include_email=False)` | Chỉ gọi `qs.alias(search_speaker_name=...)` (không gọi `speaker_email_expression`), `filter(Q(search_speaker_name__icontains="bob"))` | Đúng như kết quả mong đợi | Pass |
| V2-193-BB-03 | query: P1; prefix: P2; include_email: P1; or_q: P2 | stub `speaker_name_expression`, `speaker_email_expression`, `qs` | `search_speakers(qs, "carol", prefix="speakers__", include_email=True, or_q=Q(code__icontains="carol"))` | Truyền `prefix="speakers__"` vào cả hai expression; `filter` ghép OR với `Q(code__icontains="carol")` | Đúng như kết quả mong đợi | Pass |
| V2-193-BB-04 | query: P2; prefix: P2; include_email: P2; or_q: P2 | stub `speaker_name_expression`, `qs` | `search_speakers(qs, "", prefix="user__", include_email=False, or_q=Q(title__icontains="x"))` | Truyền `prefix="user__"` vào `speaker_name_expression`; `filter` ghép OR `Q(title__icontains="x")` với `Q(search_speaker_name__icontains="")` | Đúng như kết quả mong đợi | Pass |
