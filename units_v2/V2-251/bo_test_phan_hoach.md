# V2-251 · `ActivityLog.detail_url` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/models/log.py` (dòng 106–112)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_251_ActivityLog_detail_url.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.event``, ``self.pk``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.event` | P1: đối tượng có `slug` (khác `None`) → trả về URL chi tiết lịch sử sự kiện `orga:event.history.detail`; P2: `None` → trả về URL chi tiết log quản trị `orga:admin.log.detail` | không có | không có biên số – chỉ phân hoạch |
| `self.pk` | P1: số nguyên dương (vd: `1`, `42`) | P2: `None` (không khớp regex URL `int:pk` → `NoReverseMatch`) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-251-BB-01 | `self.event`: P1; `self.pk`: P1 | `self_stub = SimpleNamespace(event=SimpleNamespace(slug="demo"), pk=42)` | `ActivityLog.detail_url.func(self_stub)` | Bằng `reverse("orga:event.history.detail", kwargs={"event": "demo", "pk": 42})` | Đúng như kết quả mong đợi | Pass |
| V2-251-BB-02 | `self.event`: P2; `self.pk`: P1 | `self_stub = SimpleNamespace(event=None, pk=7)` | `ActivityLog.detail_url.func(self_stub)` | Bằng `reverse("orga:admin.log.detail", kwargs={"pk": 7})` | Đúng như kết quả mong đợi | Pass |
| V2-251-BB-03 | `self.event`: P2; `self.pk`: P2 (Invalid) | `self_stub = SimpleNamespace(event=None, pk=None)` | `ActivityLog.detail_url.func(self_stub)` | Ném `NoReverseMatch` | Đúng như kết quả mong đợi | Pass |
