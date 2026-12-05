# V2-296 · `clean_cached_files` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/receivers.py` (dòng 31–37)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_296_clean_cached_files.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `Tập `CachedFile` hết hạn (`expires < now()`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``sender``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `Tập `CachedFile` hết hạn (`expires < now()`)` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lượng tệp hết hạn trong vòng lặp: 0, 1, 2 | Xét biên mạnh (OFAT) |
| ``sender`` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-296-BB-03 | Biên | số `CachedFile` hết hạn = 0 | `CachedFile.objects.filter(expires__lt=fixed_now)` trả về `[]` | `clean_cached_files(sender=None)` | Không gọi `delete()`, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-296-BB-04 | Cận biên | số `CachedFile` hết hạn = 1 | `CachedFile.objects.filter(expires__lt=fixed_now)` trả về `[cf1]` | `clean_cached_files(sender=None)` | Gọi `cf1.delete()` đúng 1 lần, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-296-BB-05 | Cận biên | số `CachedFile` hết hạn = 2 | `CachedFile.objects.filter(expires__lt=fixed_now)` trả về `[cf1, cf2]` | `clean_cached_files(sender=None)` | Gọi `cf1.delete()` và `cf2.delete()` mỗi cái 1 lần, trả về `None` | Đúng như kết quả mong đợi | Pass |
