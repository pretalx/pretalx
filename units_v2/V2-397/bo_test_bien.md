# V2-397 · `is_speaker` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/rules.py` (dòng 67–71)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_397_is_speaker.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``obj``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``user``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``obj`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử của `obj.speakers.all()`: `0`, `1`, `2` (biên vòng lặp `any(...)`) | Xét biên mạnh (OFAT) |
| ``user`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-397-BB-07 | Biên | `len(obj.speakers.all()) = 0` (biên dưới vòng lặp) | `user(pk=1, is_anonymous=False)`, `obj._state.adding=False` | `speakers=[]` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-397-BB-08 | Cận biên | `len(obj.speakers.all()) = 1` (`min + 1`, khớp) | `user(pk=1, is_anonymous=False)`, `obj._state.adding=False` | `speakers=[user_id=1]` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-397-BB-09 | Cận biên | `len(obj.speakers.all()) = 2` (`min + 2`, khớp ở phần tử thứ 2) | `user(pk=2, is_anonymous=False)`, `obj._state.adding=False` | `speakers=[user_id=1, user_id=2]` | `True` | Đúng như kết quả mong đợi | Pass |
