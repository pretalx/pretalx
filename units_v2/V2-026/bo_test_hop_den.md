# Bộ kiểm thử Hộp đen hợp nhất — V2-026 (`BulkTagging.post`)

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_026_BulkTagging_post.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `khoá s-<code> với value=='on'` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số code chọn: 0, 1, 2.
  - `số submission khớp code trong queryset (count)` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `tag_form (tags, action)`, `Input [self, request] → action`, `next url (get_next_url)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `tag_form (tags, action)` | int / số lượng phần tử | Norm (mặc định hợp lệ) | F1: tags ⊆ event.tags, action ∈ {add, remove} | F2: tags rỗng/thiếu; F3: action ngoài choices (vd 'toggle') | Không có biên số – chỉ phân hoạch |
| `Input [self, request] → action` | int / số lượng phần tử | Norm (mặc định hợp lệ) | A1: 'add'; A2: 'remove' | - | Không có biên số – chỉ phân hoạch |
| `khoá s-<code> với value=='on'` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | K1: có ≥1 | K2: không có (hoặc value khác 'on') | số code chọn: 0, 1, 2 |
| `số submission khớp code trong queryset (count)` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | N1: >=1 | N0: 0 | 0, 1, 2 |
| `next url (get_next_url)` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | X1: có next hợp lệ → redirect; X2: không có → render lại | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U099-BB-01` | Phân hoạch | tag_form: F1; action: A1; khoá s-: K1; count: N1; next: X2 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=add, s-A=on | A.tags chứa T1; message success 'Added tags to 1 proposals.'; 200 render (không có next) | Đúng như kết quả mong đợi | **Pass** |
| `U099-BB-02` | Phân hoạch | tag_form: F1; action: A2; khoá s-: K1; count: N1; next: X1 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission; A đã có T1 | POST /?next=/orga/event/e/submissions/ với tags=T1, action=remove, s-A=on (next đọc từ query string) | A không còn T1; message success 'Removed tags from 1 proposals.'; 302 redirect tới /orga/event/e/submissions/ | Đúng như kết quả mong đợi | **Pass** |
| `U099-BB-03` | Phân hoạch | tag_form: F2 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST action=add (không có tags), s-A=on | message error error_saving_changes; 200 render lại (self.get); A không đổi tag | Đúng như kết quả mong đợi | **Pass** |
| `U099-BB-04` | Phân hoạch | tag_form: F3 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=toggle, s-A=on | message error error_saving_changes; 200; không đổi | Đúng như kết quả mong đợi | **Pass** |
| `U099-BB-05` | Phân hoạch | khoá s-: K2 (value != 'on') | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=add, s-A=off | message warning 'No proposals were selected.'; A không có T1 | Đúng như kết quả mong đợi | **Pass** |
| `U099-BB-06` | Phân hoạch | count: N0 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=add, s-NOPE=on | Không đổi DB; KHÔNG có message nào; 200 [NGHI LỖI: người dùng không được báo là 0 proposal được xử lý] | Đúng như kết quả mong đợi | **Pass** |
| `U099-BB-07` | Biên | số code chọn = 0 (min-1) | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=add (không có s-) | message warning 'No proposals were selected.'; 200 | Đúng như kết quả mong đợi | **Pass** |
| `U099-BB-08` | Cận biên | số code chọn = 1 (min) | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=add, s-A=on | A.tags chứa T1; message success 'Added tags to 1 proposals.'; 200 render (không có next) | Đúng như kết quả mong đợi | **Pass** |
| `U099-BB-09` | Cận biên | số code chọn = 2 (min+1) | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission; A và B đã có T1 | POST tags=T1, action=remove, s-A=on, s-B=on | A, B không còn T1; message success 'Removed tags from 2 proposals.' | Đúng như kết quả mong đợi | **Pass** |
