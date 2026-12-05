# V2-325 · `ResetView.get_success_url` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/auth.py` (dòng 100–105)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_325_ResetView_get_success_url.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `self.request.event`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.request.event | P1: có đối tượng `event` truthy với `.slug` → URL đăng nhập của sự kiện (`orga:event.login`); P2: `self.request.event = None` → URL đăng nhập chung (`orga:login`); P3: `self.request` không có thuộc tính `event` → URL đăng nhập chung (`orga:login`) | không có phân hoạch không hợp lệ | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-325-BB-01 | self.request.event: P1 | `self.request = SimpleNamespace(event=SimpleNamespace(slug="democon"))` | `ResetView.get_success_url(self_gia)` | Trả về `reverse("orga:event.login", kwargs={"event": "democon"})` | Đúng như kết quả mong đợi | Pass |
| V2-325-BB-02 | self.request.event: P2 | `self.request = SimpleNamespace(event=None)` | `ResetView.get_success_url(self_gia)` | Trả về `reverse("orga:login")` | Đúng như kết quả mong đợi | Pass |
| V2-325-BB-03 | self.request.event: P3 | `self.request = SimpleNamespace()` (không có thuộc tính `event`) | `ResetView.get_success_url(self_gia)` | Trả về `reverse("orga:login")` | Đúng như kết quả mong đợi | Pass |
