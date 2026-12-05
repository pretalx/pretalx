# Bộ kiểm thử Hộp đen hợp nhất — V2-351 (`SubmissionDelete.action_object_name`)

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_351_SubmissionDelete_action_object_name.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `use_confirm_dialog (HX-Request và HX-Target)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `use_confirm_dialog (HX-Request và HX-Target)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | D1: HX-Request có và target=='dialog-action-confirm-content' | D2: không có HX-Request; D3: có HX-Request nhưng target khác | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U380-BB-01` | Phân hoạch | use_confirm_dialog: D1 | user orga quyền state_change_submission; submission ABC title 'My Talk' | GET delete với header HX-Request: true, HX-Target: dialog-action-confirm-content | 'My Talk' (submission.title) | Đúng như kết quả mong đợi | **Pass** |
| `U380-BB-02` | Phân hoạch | use_confirm_dialog: D2 | user orga quyền state_change_submission; submission ABC title 'My Talk' | GET delete thông thường | '' (chuỗi rỗng) | Đúng như kết quả mong đợi | **Pass** |
| `U380-BB-03` | Phân hoạch | use_confirm_dialog: D3 | user orga quyền state_change_submission; submission ABC title 'My Talk' | GET với HX-Request: true, HX-Target: main | '' | Đúng như kết quả mong đợi | **Pass** |
