# V2-065 · `update_token_events` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/domain/auth_token.py` (dòng 10–33)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_065_update_token_events.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `token.user.get_events_with_any_permission()`, `token.limit_events so với permitted`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `token.user.is_administrator`, `token.all_events`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `token.user.get_events_with_any_permission()` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số sự kiện còn quyền: 0 và 1 | Xét biên mạnh (OFAT) |
| `token.limit_events so với permitted` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số sự kiện còn lại trong limit_events sau khi gỡ: 0 và 1 | Xét biên mạnh (OFAT) |
| `token.user.is_administrator` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `token.all_events` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-065-BB-07 | Biên | all_events=True, len(permitted) == 0 | expires=None | token (all_events=True, permitted=[]) | Token hết hạn (expires=now), gọi save() | Đúng như kết quả mong đợi | Pass |
| V2-065-BB-08 | Cận biên | all_events=True, len(permitted) == 1 | expires=None | token (all_events=True, permitted=['e1']) | Không hết hạn, không gọi save() | Đúng như kết quả mong đợi | Pass |
| V2-065-BB-09 | Biên | all_events=False, số sự kiện còn lại sau khi gỡ == 0 | limit_events=['e1'], permitted=[] | token | Gỡ 'e1', token hết hạn, gọi save() | Đúng như kết quả mong đợi | Pass |
| V2-065-BB-10 | Cận biên | all_events=False, số sự kiện còn lại sau khi gỡ == 1 | limit_events=['e1', 'e2'], permitted=['e1'] | token | Gỡ 'e2', còn 'e1', không hết hạn, không gọi save() | Đúng như kết quả mong đợi | Pass |
