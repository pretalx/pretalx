# V2-277 · `CRUDView.get_generic_title` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 500–503)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_277_CRUDView_get_generic_title.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `instance`, `self.model._meta.object_name`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| instance | P1: đối tượng truthy → trả về `str(instance)`; P2: `None` (mặc định) hoặc falsy → trả về `self.model._meta.object_name` | không có | không có biên số – chỉ phân hoạch |
| self.model._meta.object_name | P1: chuỗi tên model (ví dụ `"Room"`) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-277-BB-01 | instance: P1 | `instance` có `__str__` trả về `"Main Hall"` | `CRUDView.get_generic_title(self_gia, instance=obj)` | Trả về `"Main Hall"` | Đúng như kết quả mong đợi | Pass |
| V2-277-BB-02 | instance: P2 (`None`); model: P1 | `self.model._meta.object_name = "Room"` | `CRUDView.get_generic_title(self_gia)` | Trả về `"Room"` | Đúng như kết quả mong đợi | Pass |
| V2-277-BB-03 | instance: P2 (falsy `""`); model: P1 | `self.model._meta.object_name = "Track"` | `CRUDView.get_generic_title(self_gia, instance="")` | Trả về `"Track"` | Đúng như kết quả mong đợi | Pass |
