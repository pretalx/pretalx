# V2-272 · `CRUDView.permission_denied` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 340–347)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_272_CRUDView_permission_denied.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `self.request.event`, `self.request.user.is_anonymous`, `self.request.resolver_match.namespaces`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.request.event | P1: có `event` khác `None` (truthy); P2: không có `event` hoặc `event=None` | không có | không có biên số – chỉ phân hoạch |
| self.request.user.is_anonymous | P1: `True` (người dùng ẩn danh); P2: `False` (đã đăng nhập) | không có | không có biên số – chỉ phân hoạch |
| self.request.resolver_match.namespaces | P1: chứa `"cfp"`; P2: không chứa `"cfp"` (ví dụ `["orga"]`) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-272-BB-01 | event: P1; is_anonymous: P1; namespaces: P1 | Stub `get_login_redirect` trả về redirect response | `CRUDView.permission_denied(self_gia)` với `event=obj`, `is_anonymous=True`, `namespaces=["cfp"]` | Trả về kết quả của `get_login_redirect(self.request)` | Đúng như kết quả mong đợi | Pass |
| V2-272-BB-02 | event: P2; is_anonymous: P1; namespaces: P1 | `self.request` không có `event` (`None`) | `CRUDView.permission_denied(self_gia)` | Ném `Http404` | Đúng như kết quả mong đợi | Pass |
| V2-272-BB-03 | event: P1; is_anonymous: P2; namespaces: P1 | `event=obj`, `is_anonymous=False`, `namespaces=["cfp"]` | `CRUDView.permission_denied(self_gia)` | Ném `Http404` | Đúng như kết quả mong đợi | Pass |
| V2-272-BB-04 | event: P1; is_anonymous: P1; namespaces: P2 | `event=obj`, `is_anonymous=True`, `namespaces=["orga"]` | `CRUDView.permission_denied(self_gia)` | Ném `Http404` | Đúng như kết quả mong đợi | Pass |
