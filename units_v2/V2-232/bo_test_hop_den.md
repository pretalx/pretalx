# Kiểm thử Hộp đen hợp nhất — V2-232 (`SubmissionsEditView.get`)

- **File nguồn:** `src/pretalx/cfp/views/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_232_SubmissionsEditView_get.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Is_htmx(request) (header HX-Request) | P1: True (request HTMX); P2: False (request thường) | không có |
| Get_htmx_target(request) (header HX-Target) | P1: bắt đầu bằng 'table-content' (vd. 'table-content', 'table-content-signups'); P2: không bắt đầu bằng 'table-content' (vd. 'other-panel', '') | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-232-BB-01` | Phân hoạch | is_htmx: P1; HX-Target: P1 | HX-Request: true; HX-Target: table-content-1; path=/ev/me/submissions/ABC/?sort=state | view.get(request) | Render 'common/includes/table.html#table-content' với {'table': signup_table}, đặt self.object, gắn HX-Push-Url bằng full path | Đúng như kết quả mong đợi | **Pass** |
| `V2-232-BB-02` | Phân hoạch | is_htmx: P1; HX-Target: P2 | HX-Request: true; HX-Target: sidebar | view.get(request) | Ủy quyền và trả về kết quả từ super().get(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-232-BB-03` | Phân hoạch | is_htmx: P2; HX-Target: P1 | Không có HX-Request; HX-Target: table-content | view.get(request) | Ủy quyền và trả về kết quả từ super().get(request) | Đúng như kết quả mong đợi | **Pass** |
