# V2-344 · `TeamView.perform_delete` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 172–185)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_344_TeamView_perform_delete.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``warnings` (từ `check_access_permissions(self.request.organiser)`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``warnings` (từ `check_access_permissions(self.request.organiser)`)` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lượng phần tử vòng lặp `for`: `0` (biên), `1` và `2` (cận biên) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-344-BB-03 | Biên | `len(warnings) = 0` (vòng lặp 0 lần) | `check_access_permissions` trả về `[]` | `view.perform_delete()` | Không gọi `messages.warning`; gọi `messages.success`; trả về `True` | Đúng như kết quả mong đợi | Pass |
| V2-344-BB-04 | Cận biên | `len(warnings) = 1` (vòng lặp 1 lần) | `check_access_permissions` trả về `[("k1", "Only warning")]` | `view.perform_delete()` | Gọi `messages.warning` đúng 1 lần với `"Only warning"`; trả về `True` | Đúng như kết quả mong đợi | Pass |
| V2-344-BB-05 | Cận biên | `len(warnings) = 2` (vòng lặp 2 lần) | `check_access_permissions` trả về `[("k1", "W1"), ("k2", "W2")]` | `view.perform_delete()` | Gọi `messages.warning` đúng 2 lần với `"W1"`, `"W2"`; trả về `True` | Đúng như kết quả mong đợi | Pass |
