# V2-138 · `BaseCfPStep.get_prev_applicable` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 65–70)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_138_BaseCfPStep_get_prev_applicable.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self._previous` (chuỗi bước trước) & `is_applicable(request)``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self._previous` (chuỗi bước trước) & `is_applicable(request)``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self._previous` (chuỗi bước trước) & `is_applicable(request)` | P1: không có `_previous` hoặc `_previous=None`; P2: `_previous` tồn tại và `is_applicable(request)==True`; P3: `_previous` tồn tại, `is_applicable(request)==False`, nhưng có bước trước nữa khả dụng; P4: `_previous` tồn tại, mọi bước trước đều có `is_applicable(request)==False` | Không áp dụng | Độ sâu chuỗi `_previous` = 0, 1, 2 bước |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-138-BB-01 | `_previous`: P1 (không có thuộc tính `_previous`) | `step = BaseCfPStep(event)` chưa gắn `_previous` | `step.get_prev_applicable(request)` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-138-BB-02 | `_previous`: P2 (`is_applicable=True`) | `step._previous = prev1`, `prev1.is_applicable(request) -> True` | `step.get_prev_applicable(request)` | Trả về `prev1` | Đúng như kết quả mong đợi | Pass |
| V2-138-BB-03 | `_previous`: P3 (`prev1` không khả dụng, `prev2` khả dụng) | `step._previous = prev1`, `prev1._previous = prev2`, `prev1.is_applicable=False`, `prev2.is_applicable=True` | `step.get_prev_applicable(request)` | Trả về `prev2` | Đúng như kết quả mong đợi | Pass |
| V2-138-BB-04 | `_previous`: P4 (tất cả bước trước không khả dụng) | `step._previous = prev1`, `prev1._previous = prev2`, cả `prev1` và `prev2` có `is_applicable=False` | `step.get_prev_applicable(request)` | `None` | Đúng như kết quả mong đợi | Pass |
