# Bộ kiểm thử Hộp đen hợp nhất — V2-330 (`AccessCodeView.get_context_data`)

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_330_AccessCodeView_get_context_data.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `state của submission dùng access code` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số submission: 0, 1.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.action`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.action` | date (YYYY-MM-DD) | Norm (mặc định hợp lệ) | P1: 'detail' hoặc 'update' -> thêm submissions; P2: khác ('list','create') | - | Không có biên số – chỉ phân hoạch |
| `state của submission dùng access code` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: khác DRAFT -> hiện; P2: DRAFT -> loại | - | số submission: 0, 1 |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U371-BB-01` | Phân hoạch | self.action: P1; state của submission dùng access code: P1 | access code AC dùng bởi S1, S3 (submitted) | GET chi tiết AC (action update, vì detail_is_update=True) | context['submissions'] chứa S1 và S3 | Đúng như kết quả mong đợi | **Pass** |
| `U371-BB-02` | Phân hoạch | state của submission dùng access code: P2 | AC chỉ dùng bởi S2 (draft); action update | GET trang sửa AC | context['submissions'] có mặt nhưng không chứa S2 (rỗng) | Đúng như kết quả mong đợi | **Pass** |
| `U371-BB-03` | Phân hoạch | self.action: P2 | action list | GET danh sách access code | 'submissions' không có trong context | Đúng như kết quả mong đợi | **Pass** |
| `U371-BB-04` | Biên | số submission: 0 | AC chưa được dùng | GET chi tiết AC (action update) | context['submissions'] rỗng | Đúng như kết quả mong đợi | **Pass** |
| `U371-BB-05` | Cận biên | số submission: 1 | AC dùng bởi đúng S1 (submitted) | GET chi tiết AC (action update) | context['submissions'] chỉ chứa S1 | Đúng như kết quả mong đợi | **Pass** |
