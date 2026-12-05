# V2-276 · `CRUDView.reverse` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 494–498)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_276_CRUDView_reverse.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `self.namespace`, `action`, `instance`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.namespace | P1: chuỗi không rỗng (ví dụ `"orga"`) → thêm tiền tố `"{namespace}:"`; P2: `None` hoặc `""` → không thêm tiền tố | không có | không có biên số – chỉ phân hoạch |
| action | P1: tên hành động hợp lệ (ví dụ `"update"`, `"list"`) | không có | không có biên số – chỉ phân hoạch |
| instance | P1: đối tượng khác `None` (chuyển sang `get_reverse_kwargs`); P2: `None` (mặc định) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-276-BB-01 | namespace: P1 (`"orga"`); action: P1; instance: P1 | Stub `reverse`, `self.url_name="rooms"`, `self.get_reverse_kwargs` trả về `{"pk": 5}` | `CRUDView.reverse(self_gia, "update", instance=obj)` | Gọi `reverse("orga:rooms.update", kwargs={"pk": 5})` và trả về URL từ `reverse` | Đúng như kết quả mong đợi | Pass |
| V2-276-BB-02 | namespace: P2 (`None`); action: P1; instance: P2 (`None`) | Stub `reverse`, `self.url_name="rooms"`, `self.get_reverse_kwargs` trả về `{}` | `CRUDView.reverse(self_gia, "list")` | Gọi `reverse("rooms.list", kwargs={})` và trả về URL từ `reverse` | Đúng như kết quả mong đợi | Pass |
| V2-276-BB-03 | namespace: P2 (`""`); action: P1; instance: P2 (`None`) | Stub `reverse`, `self.url_name="tracks"`, `self.get_reverse_kwargs` trả về `{}` | `CRUDView.reverse(self_gia, "create")` | Gọi `reverse("tracks.create", kwargs={})` và trả về URL từ `reverse` | Đúng như kết quả mong đợi | Pass |
