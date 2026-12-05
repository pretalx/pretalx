# U165 · `custom_domain_points_to_site` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/validators/event.py` (dòng 114–146)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U165_custom_domain_points_to_site.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `so khớp`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `value`, `settings.SITE_HOST`, `custom_resolution`, `_resolve_host(SITE_HOST)`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `so khớp` | int / miền có thứ tự (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | ¦custom_ips ∩ site_ips¦: 0, 1 | Xét biên mạnh (OFAT) |
| `value` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `settings.SITE_HOST` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `custom_resolution` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `_resolve_host(SITE_HOST)` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U165-BB-09 | Biên | khớp: P2 / giao = 1 | _resolve_host(SITE_HOST)=('a',{'1.2.3.4','5.6.7.8'}) | custom_resolution=('b',{'1.2.3.4'}) | True | Đúng như kết quả mong đợi | Pass |
| U165-BB-10 | Cận biên | khớp: P3 / giao = 0 (ngay dưới biên 1) | _resolve_host(SITE_HOST)=('a',{'5.6.7.8'}) | custom_resolution=('b',{'1.2.3.4'}) | False | Đúng như kết quả mong đợi | Pass |
