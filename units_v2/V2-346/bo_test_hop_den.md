# Kiểm thử Hộp đen hợp nhất — V2-346 (`OrganiserDetail.get_context_data`)

- **File nguồn:** `src/pretalx/orga/views/organiser.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_346_OrganiserDetail_get_context_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.user.is_administrator | P1: True; P2: False | — |
| Request.organiser | P1: có; P2: None/không có thuộc tính | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-346-BB-01` | Phân hoạch | request.user.is_administrator: P1; request.organiser: P1 | user is_administrator=True; request.organiser=org | GET trang organiser | context['submit_buttons_extra']==[delete_link(org.orga_urls.delete)]; context['submit_buttons'] là list 1 Button | Đúng như kết quả mong đợi | **Pass** |
| `V2-346-BB-02` | Phân hoạch | request.user.is_administrator: P2 | user thường có quyền organiser; request.organiser=org | GET trang organiser | 'submit_buttons_extra' không có; submit_buttons có 1 Button | Đúng như kết quả mong đợi | **Pass** |
| `V2-346-BB-03` | Phân hoạch | request.organiser: P2 | admin; request không có thuộc tính organiser | get_context_data() | Không AttributeError; không có 'submit_buttons_extra'; submit_buttons có 1 Button | Đúng như kết quả mong đợi | **Pass** |
