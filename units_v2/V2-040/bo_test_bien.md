# V2-040 · `User.get_events_with_any_permission` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/models/user.py` (dòng 289–311)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_040_User_get_events_with_any_permission.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.teams` (khi đã prefetch `"teams"`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.is_administrator``, ``"teams"` trong `self._prefetched_objects_cache``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.teams` (khi đã prefetch `"teams"`)` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số team: `0`, `1`; số event mỗi team: `0`, `1` | Xét biên mạnh (OFAT) |
| ``self.is_administrator`` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``"teams"` trong `self._prefetched_objects_cache`` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-040-BB-07 | Biên | `len(teams) = 0` (min) | `_prefetched_objects_cache = {"teams": []}`, `teams = []` | `get_events_with_any_permission()` | `list(result) == []` | Đúng như kết quả mong đợi | Pass |
| V2-040-BB-08 | Cận biên | `len(teams) = 1`, `len(organiser.events) = 0` | 1 team `all_events=True`, `organiser.events = []` | `get_events_with_any_permission()` | `list(result) == []` | Đúng như kết quả mong đợi | Pass |
| V2-040-BB-09 | Cận biên | `len(teams) = 1`, `len(organiser.events) = 1` | 1 team `all_events=True`, `organiser.events = [ev1]` | `get_events_with_any_permission()` | `list(result) == [ev1]` | Đúng như kết quả mong đợi | Pass |
| V2-040-BB-10 | Biên | `len(teams) = 1`, `len(limit_events) = 0` | 1 team `all_events=False`, `limit_events = []` | `get_events_with_any_permission()` | `list(result) == []` | Đúng như kết quả mong đợi | Pass |
| V2-040-BB-11 | Cận biên | `len(teams) = 1`, `len(limit_events) = 1` | 1 team `all_events=False`, `limit_events = [ev1]` | `get_events_with_any_permission()` | `list(result) == [ev1]` | Đúng như kết quả mong đợi | Pass |
