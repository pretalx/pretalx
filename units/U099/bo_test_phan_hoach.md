# U099 · `BulkTagging.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/review.py` (dòng 409–450)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U099_BulkTagging_post.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| tag_form (tags, action) | F1: tags ⊆ event.tags, action ∈ {add, remove} | F2: tags rỗng/thiếu; F3: action ngoài choices (vd 'toggle') | không có biên số – chỉ phân hoạch |
| Input [self, request] → action | A1: 'add'; A2: 'remove' | - | không có biên số – chỉ phân hoạch |
| khoá s-<code> với value=='on' | K1: có ≥1 | K2: không có (hoặc value khác 'on') | số code chọn: 0, 1, 2 |
| số submission khớp code trong queryset (count) | N1: >=1 | N0: 0 | 0, 1, 2 |
| next url (get_next_url) | X1: có next hợp lệ → redirect; X2: không có → render lại | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U099-BB-01 | tag_form: F1; action: A1; khoá s-: K1; count: N1; next: X2 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=add, s-A=on | A.tags chứa T1; message success 'Added tags to 1 proposals.'; 200 render (không có next) | Đúng như kết quả mong đợi | Pass |
| U099-BB-02 | tag_form: F1; action: A2; khoá s-: K1; count: N1; next: X1 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission; A đã có T1 | POST /?next=/orga/event/e/submissions/ với tags=T1, action=remove, s-A=on (next đọc từ query string) | A không còn T1; message success 'Removed tags from 1 proposals.'; 302 redirect tới /orga/event/e/submissions/ | Đúng như kết quả mong đợi | Pass |
| U099-BB-03 | tag_form: F2 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST action=add (không có tags), s-A=on | message error error_saving_changes; 200 render lại (self.get); A không đổi tag | Đúng như kết quả mong đợi | Pass |
| U099-BB-04 | tag_form: F3 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=toggle, s-A=on | message error error_saving_changes; 200; không đổi | Đúng như kết quả mong đợi | Pass |
| U099-BB-05 | khoá s-: K2 (value != 'on') | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=add, s-A=off | message warning 'No proposals were selected.'; A không có T1 | Đúng như kết quả mong đợi | Pass |
| U099-BB-06 | count: N0 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=add, s-NOPE=on | Không đổi DB; KHÔNG có message nào; 200 [NGHI LỖI: người dùng không được báo là 0 proposal được xử lý] | Đúng như kết quả mong đợi | Pass |
