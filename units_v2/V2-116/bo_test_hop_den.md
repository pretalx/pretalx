# Bộ kiểm thử Hộp đen hợp nhất — V2-116 (`collect_signal`)

- **File nguồn:** `src/pretalx/orga/context_processors.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_116_collect_signal.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - ``signal` (kết quả `send_robust(**kwargs)`)` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử `send_robust`: 0, 1, 2; độ dài `response` khi là `list`: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `signal (kết quả send_robust(**kwargs))`, `kwargs`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `signal (kết quả send_robust(**kwargs))` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: danh sách rỗng []; P2: chứa response là giá trị đơn không phải Exception và không phải list; P3: chứa response là list (gồm phần tử thường và/hoặc Exception); P4: chứa response là Exception đơn lẻ | — | Không có biên số – chỉ phân hoạch |
| `kwargs` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: dict rỗng {} hoặc có đối số hợp lệ | P2: không phải mapping (vd None) → TypeError | Không có biên số – chỉ phân hoạch |
| ``signal` (kết quả `send_robust(**kwargs)`)` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số phần tử `send_robust`: 0, 1, 2; độ dài `response` khi là `list`: 0, 1, 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-116-BB-01` | Phân hoạch | signal: P1; kwargs: P1 | signal.send_robust trả về [] | collect_signal(signal, {}) | Trả về [] và chuyển tiếp kwargs cho send_robust | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-02` | Phân hoạch | signal: P2; kwargs: P1 | signal.send_robust trả về [('r1', {'label': 'A'}), ('r2', 'item')] | collect_signal(signal, {'sender': 'ev'}) | Trả về [{'label': 'A'}, 'item'] và nhận sender='ev' | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-03` | Phân hoạch | signal: P3; kwargs: P1 | signal.send_robust trả về [('r1', ['a', ValueError('err'), 'b'])] | collect_signal(signal, {}) | Trả về ['a', 'b'] (lọc bỏ ValueError) | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-04` | Phân hoạch | signal: P4; kwargs: P1 | signal.send_robust trả về [('r1', RuntimeError('boom'))] | collect_signal(signal, {}) | Trả về [] (bỏ qua RuntimeError) | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-05` | Phân hoạch | signal: P2 + P3 + P4; kwargs: P1 | signal.send_robust trả về hỗn hợp: giá trị đơn, list có Exception, và Exception đơn | collect_signal(signal, {'k': 1}) | Trả về các giá trị hợp lệ theo đúng thứ tự, bỏ qua mọi Exception | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-06` | Phân hoạch | signal: P1; kwargs: P2 | signal hợp lệ | collect_signal(signal, None) | Ném TypeError khi giải nén **kwargs | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-07` | Biên | số phần tử send_robust: 0 (min, vòng lặp 0 lần) | signal trả về [] | collect_signal(signal, {}) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-08` | Cận biên | số phần tử send_robust: 1 (min+1, vòng lặp 1 lần) | signal trả về [('r1', 'only')] | collect_signal(signal, {}) | ['only'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-09` | Cận biên | số phần tử send_robust: 2 (vòng lặp 2 lần) | signal trả về [('r1', 'first'), ('r2', 'second')] | collect_signal(signal, {}) | ['first', 'second'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-10` | Biên | độ dài response khi là list: 0 (min) | signal trả về [('r1', [])] | collect_signal(signal, {}) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-11` | Cận biên | độ dài response khi là list: 1 (min+1) | signal trả về [('r1', ['x'])] | collect_signal(signal, {}) | ['x'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-12` | Cận biên | độ dài response khi là list: 2 (1 hợp lệ + 1 Exception) | signal trả về [('r1', ['x', KeyError('k')])] | collect_signal(signal, {}) | ['x'] | Đúng như kết quả mong đợi | **Pass** |
