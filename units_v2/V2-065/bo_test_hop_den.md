# Bộ kiểm thử Hộp đen hợp nhất — V2-065 (`update_token_events`)

- **File nguồn:** `src/pretalx/person/domain/auth_token.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_065_update_token_events.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `token.user.get_events_with_any_permission()` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số sự kiện còn quyền: 0 và 1.
  - `token.limit_events so với permitted` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số sự kiện còn lại trong limit_events sau khi gỡ: 0 và 1.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `token.user.is_administrator`, `token.all_events`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `token.user.is_administrator` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: True → return sớm; P2: False | - | Không có biên số – chỉ phân hoạch |
| `token.all_events` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True; P2: False | - | Không có biên số – chỉ phân hoạch |
| `token.user.get_events_with_any_permission()` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng; P2: không rỗng | - | số sự kiện còn quyền: 0 và 1 |
| `token.limit_events so với permitted` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: limit_events ⊆ permitted (to_remove rỗng); P2: giao một phần (còn lại ≥ 1 sau khi gỡ); P3: không giao (còn lại 0 sau khi gỡ) | - | số sự kiện còn lại trong limit_events sau khi gỡ: 0 và 1 |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-065-BB-01` | Phân hoạch | is_administrator: P1 (True) | all_events=True, permitted=[] | token (admin) | Trả về None, không đặt expires, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-02` | Phân hoạch | is_administrator: P2; all_events: P1; permitted: P1 (rỗng) | expires=None | token (all_events=True, permitted=[]) | token.expires == now(), gọi token.save(update_fields=['expires']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-03` | Phân hoạch | is_administrator: P2; all_events: P1; permitted: P2 (có sự kiện) | expires=None | token (all_events=True, permitted=[e1]) | token.expires vẫn None, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-04` | Phân hoạch | is_administrator: P2; all_events: P2; limit_events: P1 (to_remove rỗng) | limit_events=[e1], permitted=[e1, e2] | token | Không gọi remove(), không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-05` | Phân hoạch | is_administrator: P2; all_events: P2; limit_events: P2 (còn lại 1 sự kiện) | limit_events=[e1, e2], permitted=[e1] | token | Gỡ e2 khỏi limit_events, không đặt expires, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-06` | Phân hoạch | is_administrator: P2; all_events: P2; limit_events: P3 (còn lại 0 sự kiện) | limit_events=[e2], permitted=[e1] | token | Gỡ e2, đặt token.expires == now(), gọi token.save(update_fields=['expires']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-07` | Biên | all_events=True, len(permitted) == 0 | expires=None | token (all_events=True, permitted=[]) | Token hết hạn (expires=now), gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-08` | Cận biên | all_events=True, len(permitted) == 1 | expires=None | token (all_events=True, permitted=['e1']) | Không hết hạn, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-09` | Biên | all_events=False, số sự kiện còn lại sau khi gỡ == 0 | limit_events=['e1'], permitted=[] | token | Gỡ 'e1', token hết hạn, gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-10` | Cận biên | all_events=False, số sự kiện còn lại sau khi gỡ == 1 | limit_events=['e1', 'e2'], permitted=['e1'] | token | Gỡ 'e2', còn 'e1', không hết hạn, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
