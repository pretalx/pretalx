# Bộ kiểm thử Hộp đen hợp nhất — V2-060 (`FormSignalMixin.extra_forms`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_060_FormSignalMixin_extra_forms.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `signal.send_robust(...) responses` — Kiểu/bước: `datetime (ε = 1 giây)`, `nom`: `mốc thời gian giữa khoảng hợp lệ`, Biên & cận biên: số phần tử responses (0, 1, 2); độ dài response khi là list (0, 1, 2).
  - ``signal.send_robust(...)` responses` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử `responses` (0, 1, 2); độ dài `response` khi là `list` (0, 1, 2).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.extra_forms_signal`, `self.request`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.extra_forms_signal` | int / miền có thứ tự | Norm (mặc định hợp lệ) | P1: None / "" → trả về []; P2: đường dẫn signal hợp lệ | — | Không có biên số – chỉ phân hoạch |
| `self.request` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: có request.event; P2: không có request.event (sender=None) | — | Không có biên số – chỉ phân hoạch |
| `signal.send_robust(...) responses` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: response là list các form → extend; P2: response là đối tượng form đơn truthy → append; P3: response là None/falsy → bỏ qua; P4: response là Exception → bỏ qua | — | số phần tử responses (0, 1, 2); độ dài response khi là list (0, 1, 2) |
| ``signal.send_robust(...)` responses` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số phần tử `responses` (0, 1, 2); độ dài `response` khi là `list` (0, 1, 2) |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-060-BB-01` | Phân hoạch | signal: P1 | extra_forms_signal=None | view.extra_forms | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-02` | Phân hoạch | signal: P2; request: P1; response: P1 | send_robust trả về [(r1, ["f1", "f2"])] | view.extra_forms | Trả về ["f1", "f2"], sender=request.event | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-03` | Phân hoạch | signal: P2; request: P2; response: P2 | request không có event; send_robust trả về [(r1, "single_form")] | view.extra_forms | Trả về ["single_form"], sender=None | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-04` | Phân hoạch | signal: P2; response: P3 | send_robust trả về [(r1, None)] | view.extra_forms | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-05` | Phân hoạch | signal: P2; response: P4 | send_robust trả về [(r1, RuntimeError("boom")), (r2, "ok_form")] | view.extra_forms | Bỏ qua RuntimeError, trả về ["ok_form"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-06` | Biên | send_robust trả về 0 phần tử ([]) | responses=[] | view.extra_forms | Trả về [] (vòng lặp 0 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-07` | Cận biên | send_robust trả về 1 phần tử | responses=[(r1, "f1")] | view.extra_forms | Trả về ["f1"] (vòng lặp 1 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-08` | Cận biên | send_robust trả về 2 phần tử | responses=[(r1, "f1"), (r2, "f2")] | view.extra_forms | Trả về ["f1", "f2"] (vòng lặp 2 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-09` | Biên | response là list độ dài 0 ([]) | responses=[(r1, [])] | view.extra_forms | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-10` | Cận biên | response là list độ dài 1 (["f1"]) | responses=[(r1, ["f1"])] | view.extra_forms | Trả về ["f1"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-11` | Cận biên | response là list độ dài 2 (["f1", "f2"]) | responses=[(r1, ["f1", "f2"])] | view.extra_forms | Trả về ["f1", "f2"] | Đúng như kết quả mong đợi | **Pass** |
