# V2-188 · `UserApiToken.get_endpoint_permissions_display` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/models/auth_token.py` (dòng 170–181)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_188_UserApiToken_get_endpoint_permissions_display.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.endpoints``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.endpoints`` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số endpoint có quyền: `0`, `1`, `2`; số quyền trên một endpoint: `0` (bỏ qua) vs `1` (đưa vào kết quả) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-188-BB-06 | Biên | `len(self.endpoints) == 0` (min) | `self.endpoints = {}` | `get_endpoint_permissions_display()` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-188-BB-07 | Biên | `len(self.endpoints["events"]) == 0` (min) | `self.endpoints = {"events": []}` | `get_endpoint_permissions_display()` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-188-BB-08 | Cận biên | `len(self.endpoints) == 1`, `len(permissions) == 1` (min+1) | `self.endpoints = {"events": ["list"]}` | `get_endpoint_permissions_display()` | `[("/events", [str(label_list)])]` | Đúng như kết quả mong đợi | Pass |
| V2-188-BB-09 | Cận biên | `len(self.endpoints) == 2`, `len(permissions) == 2` | `self.endpoints = {"teams": ["list", "create"], "events": ["retrieve", "destroy"]}` | `get_endpoint_permissions_display()` | `[("/teams", [str(label_list), str(label_create)]), ("/events", [str(label_retrieve), str(label_destroy)])]` | Đúng như kết quả mong đợi | Pass |
