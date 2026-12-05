# U140 · `post_create_event` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/domain/event.py` (dòng 54–84)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U140_post_create_event.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `display_settings`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `deadline`, `event.logo`, `user.teams (quyền điều khiển)`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `display_settings` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số khoá truthy: 0, 1, 2 (0 → không save; ≥1 → save) | Xét biên mạnh (OFAT) |
| `deadline` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `event.logo` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `user.teams (quyền điều khiển)` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U140-BB-05 | Biên | display_settings: P3 / 0 khoá truthy | event.display_settings ban đầu = X | display_settings={'header_pattern':'','imprint_url':None} | display_settings giữ nguyên X; không gọi event.save(update_fields=['display_settings']) | Đúng như kết quả mong đợi | Pass |
| U140-BB-06 | Cận biên | display_settings: 1 khoá truthy | event.display_settings ban đầu = {'header_pattern':''} | display_settings={'header_pattern':'topo','imprint_url':None} | event.display_settings['header_pattern']=='topo'; event.save(update_fields=['display_settings']) gọi đúng 1 lần | Đúng như kết quả mong đợi | Pass |
