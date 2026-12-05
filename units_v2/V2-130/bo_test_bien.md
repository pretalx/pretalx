# V2-130 · `UserTokenAuthentication.authenticate_credentials` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/api/auth.py` (dòng 26–46)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_130_UserTokenAuthentication_authenticate_credentials.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``token.last_used` (so với `timestamp - 1 phút`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``key` (tra cứu trong `model.objects.active()`)`, ``token.user` (quyền `is_any_organiser`)`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``token.last_used` (so với `timestamp - 1 phút`)` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `timestamp - 60 giây` (bước ±1 giây: `11:58:59`, `11:59:00`, `11:59:01` với `now = 12:00:00`) | Xét biên mạnh (OFAT) |
| ``key` (tra cứu trong `model.objects.active()`)` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``token.user` (quyền `is_any_organiser`)` | bool | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-130-BB-06 | Cận biên | `token.last_used = timestamp - 61s` (`2025-01-15 11:58:59`, ngay dưới biên -1 giây) | `now = 2025-01-15 12:00:00`, token active, organiser | `auth.authenticate_credentials("k")` | Cập nhật `token.last_used = 2025-01-15 12:00:00`, gọi `token.save(update_fields=["last_used"])`, trả về `(user, token)` | Đúng như kết quả mong đợi | Pass |
| V2-130-BB-07 | Biên | `token.last_used = timestamp - 60s` (`2025-01-15 11:59:00`, đúng biên `timestamp - 1 phút`) | `now = 2025-01-15 12:00:00`, token active, organiser | `auth.authenticate_credentials("k")` | Giữ nguyên `token.last_used = 2025-01-15 11:59:00`, KHÔNG gọi `token.save()`, trả về `(user, token)` | Đúng như kết quả mong đợi | Pass |
| V2-130-BB-08 | Cận biên | `token.last_used = timestamp - 59s` (`2025-01-15 11:59:01`, ngay trên biên +1 giây) | `now = 2025-01-15 12:00:00`, token active, organiser | `auth.authenticate_credentials("k")` | Giữ nguyên `token.last_used = 2025-01-15 11:59:01`, KHÔNG gọi `token.save()`, trả về `(user, token)` | Đúng như kết quả mong đợi | Pass |
