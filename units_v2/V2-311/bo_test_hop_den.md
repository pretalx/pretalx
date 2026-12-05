# Bộ kiểm thử Hộp đen hợp nhất — V2-311 (`can_view_speaker_names`)

- **File nguồn:** `src/pretalx/orga/rules.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_311_can_view_speaker_names.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `đội reviewer của user trong event` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số team: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `Input [user, obj] → event.active_review_phase`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `đội reviewer của user trong event` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: không có team; P2: tất cả team force_hide_speaker_names=True; P3: có ít nhất 1 team không force_hide | - | số team: 0, 1, 2 |
| `Input [user, obj] → event.active_review_phase` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None; P2: phase.can_see_speaker_names=True; P3: =False | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U213-BB-01` | Phân hoạch | đội reviewer của user trong event: P1; event.active_review_phase: P3 | user không thuộc team reviewer; phase active can_see_speaker_names=False | can_view_speaker_names(user, submission) | False | Đúng như kết quả mong đợi | **Pass** |
| `U213-BB-02` | Phân hoạch | đội reviewer của user trong event: P2; event.active_review_phase: P2 | user ở 1 team reviewer force_hide_speaker_names=True; phase active can_see_speaker_names=True | can_view_speaker_names(user, submission) | False (mọi team đều force_hide, bỏ qua phase) | Đúng như kết quả mong đợi | **Pass** |
| `U213-BB-03` | Phân hoạch | đội reviewer của user trong event: P3; event.active_review_phase: P1 | user ở 1 team reviewer force_hide=False; không có review phase active | can_view_speaker_names(user, submission) | False | Đúng như kết quả mong đợi | **Pass** |
| `U213-BB-04` | Biên | số team: 0 | user không thuộc team reviewer; phase cho phép (can_see_speaker_names=True) | can_view_speaker_names(user, submission) | True | Đúng như kết quả mong đợi | **Pass** |
| `U213-BB-05` | Cận biên | số team: 1 không force_hide | user ở 1 team force_hide=False; phase cho phép | can_view_speaker_names(user, submission) | True | Đúng như kết quả mong đợi | **Pass** |
| `U213-BB-06` | Cận biên | số team: 2, 1 không force_hide | team A force_hide=True, team B False; phase cho phép | can_view_speaker_names(user, submission) | True | Đúng như kết quả mong đợi | **Pass** |
