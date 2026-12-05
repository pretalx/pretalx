# V2-052 · `Command.build_event` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/management/commands/create_test_event.py` (dòng 54–132)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_052_Command_build_event.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``User.objects.filter(is_administrator=True)``, ``self.fake.random_int(min=2, max=5)``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``end_stage``, ``slug``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``User.objects.filter(is_administrator=True)`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lượng admin: 0 vs 1 | Xét biên mạnh (OFAT) |
| ``self.fake.random_int(min=2, max=5)`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số track: 2 (min), 3 (min+1), 4 (max-1), 5 (max) | Xét biên mạnh (OFAT) |
| ``end_stage`` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``slug`` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-052-BB-06 | Biên | `administrators` có 0 phần tử | `admins=[]` | `end_stage="cfp", slug="s0"` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-052-BB-07 | Cận biên | `administrators` có 1 phần tử | `admins=[admin1]`, `track_count=2` | `end_stage="cfp", slug="s1"` | Tạo event thành công | Đúng như kết quả mong đợi | Pass |
| V2-052-BB-08 | Biên | `random_int(min=2, max=5)` trả về 2 (min) | `admins=[admin1]`, `random_int -> 2` | `end_stage="cfp", slug="t2"` | Tạo đúng 2 `Track` | Đúng như kết quả mong đợi | Pass |
| V2-052-BB-09 | Cận biên | `random_int(min=2, max=5)` trả về 3 (min+1) | `admins=[admin1]`, `random_int -> 3` | `end_stage="cfp", slug="t3"` | Tạo đúng 3 `Track` | Đúng như kết quả mong đợi | Pass |
| V2-052-BB-10 | Cận biên | `random_int(min=2, max=5)` trả về 4 (max-1) | `admins=[admin1]`, `random_int -> 4` | `end_stage="cfp", slug="t4"` | Tạo đúng 4 `Track` | Đúng như kết quả mong đợi | Pass |
| V2-052-BB-11 | Biên | `random_int(min=2, max=5)` trả về 5 (max) | `admins=[admin1]`, `random_int -> 5` | `end_stage="cfp", slug="t5"` | Tạo đúng 5 `Track` | Đúng như kết quả mong đợi | Pass |
