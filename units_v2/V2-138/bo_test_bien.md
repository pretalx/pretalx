# V2-138 · `BaseCfPStep.get_prev_applicable` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 65–70)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_138_BaseCfPStep_get_prev_applicable.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self._previous` (chuỗi bước trước) & `is_applicable(request)``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self._previous` (chuỗi bước trước) & `is_applicable(request)`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | Độ sâu chuỗi `_previous` = 0, 1, 2 bước | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-138-BB-05 | Biên | Độ sâu chuỗi `_previous` = 0 (`_previous = None`) | `step._previous = None` | `step.get_prev_applicable(request)` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-138-BB-06 | Cận biên | Độ sâu chuỗi `_previous` = 1 (1 bước trước, khả dụng) | `step._previous = s1`, `s1.is_applicable=True`, `s1._previous = None` | `step.get_prev_applicable(request)` | Trả về `s1` | Đúng như kết quả mong đợi | Pass |
| V2-138-BB-07 | Cận biên | Độ sâu chuỗi `_previous` = 2 (bước 1 không khả dụng, bước 2 khả dụng) | `step._previous = s1` (`False`), `s1._previous = s2` (`True`) | `step.get_prev_applicable(request)` | Trả về `s2` | Đúng như kết quả mong đợi | Pass |
