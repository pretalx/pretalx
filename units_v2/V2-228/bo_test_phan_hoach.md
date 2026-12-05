# V2-228 · `EventStartpage.can_submit` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/event.py` (dòng 59–62)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_228_EventStartpage_can_submit.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.request.event.cfp.is_open_without_access_code``, ``self.access_code``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.request.event.cfp.is_open_without_access_code` | P1: `True` → trả về `True`; P2: `False` → kiểm tra `self.access_code` | — | không có biên số (`bool`) – chỉ phân hoạch |
| `self.access_code` | P1: đối tượng có `is_valid=True`; P2: đối tượng có `is_valid=False`; P3: `None` | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-228-BB-01 | `is_open_without_access_code`: P1 (`True`); `access_code`: P3 (`None`) | `cfp.is_open_without_access_code = True`, `access_code = None` | `view.can_submit()` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-228-BB-02 | `is_open_without_access_code`: P2 (`False`); `access_code`: P1 (`is_valid=True`) | `cfp.is_open_without_access_code = False`, `access_code.is_valid = True` | `view.can_submit()` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-228-BB-03 | `is_open_without_access_code`: P2 (`False`); `access_code`: P2 (`is_valid=False`) | `cfp.is_open_without_access_code = False`, `access_code.is_valid = False` | `view.can_submit()` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-228-BB-04 | `is_open_without_access_code`: P2 (`False`); `access_code`: P3 (`None`) | `cfp.is_open_without_access_code = False`, `access_code = None` | `view.can_submit()` | `False` | Đúng như kết quả mong đợi | Pass |
