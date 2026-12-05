# Bộ kiểm thử Hộp đen hợp nhất — V2-193 (`search_speakers`)

- **File nguồn:** `src/pretalx/submission/domain/queries/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_193_search_speakers.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `query`, `prefix`, `include_email`, `or_q`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `query` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: chuỗi không rỗng (VD "alice"); P2: chuỗi rỗng "" | không có | không có biên số – chỉ phân hoạch |
| `prefix` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: chuỗi rỗng "" (mặc định); P2: chuỗi tiền tố quan hệ (VD "speakers__") | không có | không có biên số – chỉ phân hoạch |
| `include_email` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: True (tìm theo tên và email); P2: False (chỉ tìm theo tên) | không có | không có biên số (kiểu bool) |
| `or_q` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None (khởi tạo Q() rỗng); P2: biểu thức Q(...) không rỗng | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-193-BB-01` | Phân hoạch | query: P1; prefix: P1; include_email: P1; or_q: P1 | stub speaker_name_expression, speaker_email_expression, qs | search_speakers(qs, "alice") | Gọi qs.alias(search_speaker_name=..., search_speaker_email=...) và filter(Q(search_speaker_name__icontains="alice") \| Q(search_speaker_email__icontains="alice")) | Đúng như kết quả mong đợi | **Pass** |
| `V2-193-BB-02` | Phân hoạch | query: P1; prefix: P1; include_email: P2; or_q: P1 | stub speaker_name_expression, qs | search_speakers(qs, "bob", include_email=False) | Chỉ gọi qs.alias(search_speaker_name=...) (không gọi speaker_email_expression), filter(Q(search_speaker_name__icontains="bob")) | Đúng như kết quả mong đợi | **Pass** |
| `V2-193-BB-03` | Phân hoạch | query: P1; prefix: P2; include_email: P1; or_q: P2 | stub speaker_name_expression, speaker_email_expression, qs | search_speakers(qs, "carol", prefix="speakers__", include_email=True, or_q=Q(code__icontains="carol")) | Truyền prefix="speakers__" vào cả hai expression; filter ghép OR với Q(code__icontains="carol") | Đúng như kết quả mong đợi | **Pass** |
| `V2-193-BB-04` | Phân hoạch | query: P2; prefix: P2; include_email: P2; or_q: P2 | stub speaker_name_expression, qs | search_speakers(qs, "", prefix="user__", include_email=False, or_q=Q(title__icontains="x")) | Truyền prefix="user__" vào speaker_name_expression; filter ghép OR Q(title__icontains="x") với Q(search_speaker_name__icontains="") | Đúng như kết quả mong đợi | **Pass** |
