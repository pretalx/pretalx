# V2-236 · `url_info` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/context_processors.py` (dòng 25–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_236_url_info.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``request.resolver_match``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``request.user.is_anonymous``, ``request.path_info` (khi qua điều kiện `if`)`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``request.resolver_match`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử `namespaces` giao `{"orga", "plugins"}`: 0 (biên) vs 1 (cận biên) | Xét biên mạnh (OFAT) |
| ``request.user.is_anonymous`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``request.path_info` (khi qua điều kiện `if`)` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-236-BVA-01 | Biên | `len(namespaces) = 0` (`[]`) | `user.is_anonymous=False` | `url_info(request)` | `{}` | Đúng như kết quả mong đợi | Pass |
| V2-236-BVA-02 | Cận biên | `len(namespaces ∩ {"orga","plugins"}) = 1` (`["orga"]`) | `user.is_anonymous=False`, `resolve` trả `"dashboard"` | `url_info(request)` | `{"url_name": "dashboard"}` | Đúng như kết quả mong đợi | Pass |
| V2-236-BVA-03 | Cận biên | `len(namespaces ∩ {"orga","plugins"}) = 2` (`["orga", "plugins"]`) | `user.is_anonymous=False`, `resolve` trả `"plugin.settings"` | `url_info(request)` | `{"url_name": "plugin.settings"}` | Đúng như kết quả mong đợi | Pass |
