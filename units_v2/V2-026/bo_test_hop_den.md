# Kiểm thử Hộp đen hợp nhất — V2-026 (`BulkTagging.post`)

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_026_BulkTagging_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số bài nộp được chọn (khoá s-`<code>` = 'on') | Số lượng phần tử (bước nhảy 1) | 3 bài nộp | 0, 1, 2 bài nộp (không thể < 0) |
| Số bài nộp khớp mã trong sự kiện | Số lượng phần tử (bước nhảy 1) | 3 bài nộp | 0, 1, 2 bài nộp (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Danh sách nhãn (tags), Hành động (action), Đường dẫn chuyển hướng (next).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách nhãn (tags) | P1: có ít nhất 1 nhãn thuộc sự kiện | P2: rỗng hoặc thiếu nhãn → báo lỗi biểu mẫu |
| Hành động (action) | P1: 'add' (thêm nhãn); P2: 'remove' (gỡ nhãn) | P3: ngoài danh sách cho phép (vd 'toggle') → báo lỗi biểu mẫu |
| Số bài nộp được chọn (khoá s-`<code>` = 'on') | P1: có từ 1 bài nộp trở lên | P2: 0 bài nộp hoặc giá trị khác 'on' → cảnh báo chưa chọn bài |
| Số bài nộp khớp mã trong sự kiện | P1: có từ 1 bài nộp khớp trở lên | P2: 0 bài nộp khớp (mã không tồn tại) |
| Đường dẫn chuyển hướng (next) | P1: có đường dẫn hợp lệ → chuyển hướng; P2: không có → hiển thị lại trang | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-026-BB-01` | Phân hoạch | tag_form: F1; action: A1; khoá s-: K1; count: N1; next: X2 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=add, s-A=on | A.tags chứa T1; message success 'Added tags to 1 proposals.'; 200 render (không có next) | Đúng như kết quả mong đợi | **Pass** |
| `V2-026-BB-02` | Phân hoạch | tag_form: F1; action: A2; khoá s-: K1; count: N1; next: X1 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission; A đã có T1 | POST /?next=/orga/event/e/submissions/ với tags=T1, action=remove, s-A=on (next đọc từ query string) | A không còn T1; message success 'Removed tags from 1 proposals.'; 302 redirect tới /orga/event/e/submissions/ | Đúng như kết quả mong đợi | **Pass** |
| `V2-026-BB-03` | Phân hoạch | tag_form: F2 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST action=add (không có tags), s-A=on | message error error_saving_changes; 200 render lại (self.get); A không đổi tag | Đúng như kết quả mong đợi | **Pass** |
| `V2-026-BB-04` | Phân hoạch | tag_form: F3 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=toggle, s-A=on | message error error_saving_changes; 200; không đổi | Đúng như kết quả mong đợi | **Pass** |
| `V2-026-BB-05` | Phân hoạch | khoá s-: K2 (value != 'on') | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=add, s-A=off | message warning 'No proposals were selected.'; A không có T1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-026-BB-06` | Phân hoạch | count: N0 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=add, s-NOPE=on | Không đổi DB; KHÔNG có message nào; 200 [NGHI LỖI: người dùng không được báo là 0 proposal được xử lý] | Đúng như kết quả mong đợi | **Pass** |
| `V2-026-BB-07` | Biên | số code chọn = 0 (min-1) | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=add (không có s-) | message warning 'No proposals were selected.'; 200 | Đúng như kết quả mong đợi | **Pass** |
| `V2-026-BB-08` | Cận biên | số code chọn = 1 (min) | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=add, s-A=on | A.tags chứa T1; message success 'Added tags to 1 proposals.'; 200 render (không có next) | Đúng như kết quả mong đợi | **Pass** |
| `V2-026-BB-09` | Cận biên | số code chọn = 2 (min+1) | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission; A và B đã có T1 | POST tags=T1, action=remove, s-A=on, s-B=on | A, B không còn T1; message success 'Removed tags from 2 proposals.' | Đúng như kết quả mong đợi | **Pass** |
