# U072 · `SessionMiddleware.process_response` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/middleware/domains.py` (dòng 29–69)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U072_SessionMiddleware_process_response.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `response.status_code`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `request.session`, `cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng`, `session.accessed`, `session.modified / SESSION_SAVE_EVERY_REQUEST`, `get_expire_at_browser_close()`, `session.save()`, `request.scheme`, `request.host (cookie domain)`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `response.status_code` | int / miền có thứ tự (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | 499, 500, 501 (mốc 500) | Xét biên mạnh (OFAT) |
| `request.session` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `session.accessed` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `session.modified / SESSION_SAVE_EVERY_REQUEST` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `get_expire_at_browser_close()` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `session.save()` | date (YYYY-MM-DD) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `request.scheme` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `request.host (cookie domain)` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U072-BB-08 | Biên | response.status_code: 500 | session có dữ liệu, modified=True | response status=500 | session.save() KHÔNG được gọi; không có Set-Cookie; (Vary: Cookie nếu accessed) | Đúng như kết quả mong đợi | Pass |
| U072-BB-09 | Cận biên | response.status_code: 499 | session có dữ liệu, modified=True | response status=499 | session.save() được gọi; có Set-Cookie | Đúng như kết quả mong đợi | Pass |
| U072-BB-10 | Cận biên | response.status_code: 501 | session có dữ liệu, modified=True | response status=501 | session.save() được gọi; có Set-Cookie | Đúng như kết quả mong đợi | Pass |
