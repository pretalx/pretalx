# V2-203 · `ScheduleMixin.dispatch` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/agenda/views/schedule.py` (dòng 79–91)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_203_ScheduleMixin_dispatch.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``request.GET.get("version")``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``request.GET.get("version")`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `version`: 0 (`""`), 1 (`"1"`) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-203-BB-04 | Biên | `len(version) = 0` (`""`, biên dưới falsy) | `request.GET = {"version": ""}` | `view.dispatch(request, event="conf")` | Không redirect; trả về kết quả từ `super().dispatch` | Đúng như kết quả mong đợi | Pass |
| V2-203-BB-05 | Cận biên | `len(version) = 1` (`"1"`, cận biên min+1 truthy) | `request.GET = {"version": "1"}`, `reverse` trả về `"/conf/schedule/v/1/"` | `view.dispatch(request, event="conf")` | `HttpResponsePermanentRedirect` (301) tới `"/conf/schedule/v/1/"` | Đúng như kết quả mong đợi | Pass |
