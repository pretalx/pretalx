# Kiểm thử Hộp đen hợp nhất — V2-360 (`create_user`)

- **File nguồn:** `src/pretalx/person/domain/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_360_create_user.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Name | P1: None hoặc "" hoặc toàn khoảng trắng → ""; P2: chuỗi có khoảng trắng đầu/cuối → cắt khoảng trắng | không có |
| Password | P1: None → gọi set_unusable_password(); P2: chuỗi khác None → gọi set_password(password) | không có |
| **tham số bổ sung (locale, timezone, khác) | P1: không truyền locale/timezone → lấy mặc định get_language() và get_current_timezone_name(); P2: truyền tường minh locale, timezone và kwargs bổ sung → giữ nguyên và chuyển tiếp cho User | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-360-BB-01` | Phân hoạch | name: P1 (None); password: P1 (None); **kwargs: P1 | User, get_language -> "en", get_current_timezone_name -> "UTC" được stub | create_user(email="a@example.com", name=None) | User nhận email="a@example.com", name="", locale="en", timezone="UTC"; gọi set_unusable_password(), clean(), save(); không gọi set_password; trả về user | Đúng như kết quả mong đợi | **Pass** |
| `V2-360-BB-02` | Phân hoạch | name: P2 ("  Alice  "); password: P2 ("secret"); **kwargs: P2 | User được stub | create_user(email="b@example.com", name="  Alice  ", password="secret", locale="de", timezone="Europe/Berlin", is_active=False) | User nhận name="Alice", locale="de", timezone="Europe/Berlin", is_active=False; gọi set_password("secret"), clean(), save(); không gọi set_unusable_password | Đúng như kết quả mong đợi | **Pass** |
| `V2-360-BB-03` | Phân hoạch | name: P1 ("   "); password: P2 (""); **kwargs: P1 | User được stub | create_user(email="c@example.com", name="   ", password="") | User nhận name=""; gọi set_password("") (vì "" is not None), clean(), save() | Đúng như kết quả mong đợi | **Pass** |
