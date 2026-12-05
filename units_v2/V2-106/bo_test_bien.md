# V2-106 · `get_all_plugins` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/plugins.py` (dòng 23–43)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_106_get_all_plugins.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``apps.get_app_configs()``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``event``, ``settings.HIGHLIGHTED_PLUGINS``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``apps.get_app_configs()`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số app trong `get_app_configs()`: 0 (biên), 1, 2 (cận biên) | Xét biên mạnh (OFAT) |
| ``event`` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``settings.HIGHLIGHTED_PLUGINS`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-106-BVA-01 | Biên | `len(app_configs) = 0` | `apps.get_app_configs()` trả về `[]` | `get_all_plugins()` | Vòng lặp 0 lần; trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-106-BVA-02 | Cận biên | `len(app_configs) = 1` | 1 plugin `"pretalx Alpha"` | `get_all_plugins()` | Vòng lặp 1 lần; trả về `[Alpha]` | Đúng như kết quả mong đợi | Pass |
| V2-106-BVA-03 | Cận biên | `len(app_configs) = 2` | 2 plugin `"Beta"` và `"pretalx Alpha"` (cùng không highlighted) | `get_all_plugins()` | Vòng lặp 2 lần; sắp xếp trả về `[pretalx Alpha, Beta]` | Đúng như kết quả mong đợi | Pass |
