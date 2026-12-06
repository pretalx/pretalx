# Kiểm thử Hộp đen hợp nhất — V2-116 (`collect_signal`)

- **File nguồn:** `src/pretalx/orga/context_processors.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_116_collect_signal.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách phản hồi từ signal.send_robust | Số lượng phần tử (bước nhảy 1) | 3 phản hồi | 0 (biên, không thể < 0), 1, 2 (cận biên) |
| Danh sách giá trị trong một response dạng list | Số lượng phần tử (bước nhảy 1) | 3 phần tử | 0 (biên, không thể < 0), 1, 2 (cận biên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Từ điển đối số truyền vào (kwargs).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách phản hồi từ signal.send_robust | P1: rỗng []; P2: chứa giá trị đơn không phải Exception và không phải list; P3: chứa phần tử là list; P4: chứa Exception đơn lẻ | — |
| Danh sách giá trị trong một response dạng list | P1: rỗng []; P2: chỉ chứa giá trị thường; P3: chứa cả giá trị thường và Exception | — |
| Từ điển đối số truyền vào (kwargs) | P1: dict rỗng {} hoặc có đối số hợp lệ | P2: không phải kiểu ánh xạ (ví dụ None) gây lỗi TypeError |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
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
