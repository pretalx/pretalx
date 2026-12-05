# Kiểm thử Hộp đen hợp nhất — V2-250 (`get_language_from_user`)

- **File nguồn:** `src/pretalx/common/middleware/locale.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_250_get_language_from_user.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.user.is_authenticated | P1: True → gọi validate_language(request.user.locale, supported); P2: False → trả về None | không có |
| Request.user.locale (khi is_authenticated=True) | P1: mã ngôn ngữ thuộc supported → trả về mã ngôn ngữ; P2: mã ngôn ngữ không thuộc supported hoặc không hợp lệ → trả về None | không có |
| Supported | P1: tập không rỗng; P2: tập rỗng [] → trả về None | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-250-BB-01` | Phân hoạch | is_authenticated: P1; locale: P1; supported: P1 | request.user = SimpleNamespace(is_authenticated=True, locale="en") | get_language_from_user(request, ["en", "de"]) | "en" | Đúng như kết quả mong đợi | **Pass** |
| `V2-250-BB-02` | Phân hoạch | is_authenticated: P1; locale: P2; supported: P1 | request.user = SimpleNamespace(is_authenticated=True, locale="fr") | get_language_from_user(request, ["en", "de"]) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-250-BB-03` | Phân hoạch | is_authenticated: P1; supported: P2 | request.user = SimpleNamespace(is_authenticated=True, locale="en") | get_language_from_user(request, []) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-250-BB-04` | Phân hoạch | is_authenticated: P2 | request.user = SimpleNamespace(is_authenticated=False, locale="en") | get_language_from_user(request, ["en", "de"]) | None | Đúng như kết quả mong đợi | **Pass** |
