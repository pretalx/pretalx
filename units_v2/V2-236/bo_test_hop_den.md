# Kiểm thử Hộp đen hợp nhất — V2-236 (`url_info`)

- **File nguồn:** `src/pretalx/common/context_processors.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_236_url_info.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số namespace khớp vùng quản trị (request.resolver_match.namespaces) | Số lượng phần tử (bước nhảy 1) | 1 namespace (['orga']) | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trạng thái ẩn danh (request.user.is_anonymous), Đường dẫn yêu cầu (request.path_info).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Thông tin định tuyến (request.resolver_match) | P1: khác None và namespaces có 'orga' hoặc 'plugins'; P2: khác None và namespaces không chứa 'orga' hay 'plugins'; P3: None → trả về {} | không có |
| Trạng thái ẩn danh (request.user.is_anonymous) | P1: False (đã đăng nhập) → tiếp tục kiểm tra đường dẫn; P2: True (ẩn danh) → trả về {} | không có |
| Đường dẫn yêu cầu (request.path_info) | P1: đường dẫn khớp URL → {'url_name': <tên>}; P2: đường dẫn không khớp (ném Http404) → {'url_name': ''} | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-236-BB-01` | Phân hoạch | resolver_match: P1 (orga); is_anonymous: P1; path_info: P1 | resolve trả về url_name='event.dashboard' | url_info(request) | {'url_name': 'event.dashboard'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BB-02` | Phân hoạch | resolver_match: P1 (plugins); is_anonymous: P1; path_info: P2 | resolve ném Http404 | url_info(request) | {'url_name': ''} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BB-03` | Phân hoạch | resolver_match: P2 (cfp); is_anonymous: P1 | namespaces=['cfp'] | url_info(request) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BB-04` | Phân hoạch | resolver_match: P3 (None); is_anonymous: P1 | resolver_match=None | url_info(request) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BB-05` | Phân hoạch | resolver_match: P1 (orga); is_anonymous: P2 (True) | user.is_anonymous=True | url_info(request) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BVA-01` | Biên | len(namespaces) = 0 ([]) | user.is_anonymous=False | url_info(request) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BVA-02` | Cận biên | len(namespaces ∩ {'orga','plugins'}) = 1 (['orga']) | user.is_anonymous=False; resolve trả 'dashboard' | url_info(request) | {'url_name': 'dashboard'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BVA-03` | Cận biên | len(namespaces ∩ {'orga','plugins'}) = 2 (['orga', 'plugins']) | user.is_anonymous=False; resolve trả 'plugin.settings' | url_info(request) | {'url_name': 'plugin.settings'} | Đúng như kết quả mong đợi | **Pass** |
