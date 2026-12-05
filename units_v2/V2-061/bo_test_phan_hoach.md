# V2-061 · `PermissionRequired.permission_action` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 175–189)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_061_PermissionRequired_permission_action.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `self.kwargs`, `self.create_permission_required`, `self._check_permission(create_perm)`, `self._check_permission(write_perm)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`self.kwargs`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.kwargs | P1: khác rỗng và không chứa 'pk', 'code' → nhánh tạo mới; P2: chứa 'pk' hoặc 'code' → nhánh sửa/xem; P3: rỗng hoặc None → nhánh sửa/xem | - | số khóa không phải pk/code trong kwargs: 0 ({}) và 1 ({'event': 'demo'}) |
| self.create_permission_required | P1: chuỗi quyền khác rỗng; P2: None / chuỗi rỗng | - | không có biên số – chỉ phân hoạch |
| self._check_permission(create_perm) | P1: True → 'create'; P2: False → Http404 | - | không có biên số – chỉ phân hoạch |
| self._check_permission(write_perm) | P1: True → 'create' hoặc 'edit'; P2: False → 'view' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-061-BB-01 | self.kwargs: P1; create_permission_required: P1; check(create): P1 | create_permission_required='event.create', _check_permission('event.create')=True | kwargs={'event': 'demo'} | Trả về 'create' | Đúng như kết quả mong đợi | Pass |
| V2-061-BB-02 | self.kwargs: P1; create_permission_required: P1; check(create): P2 | create_permission_required='event.create', _check_permission('event.create')=False | kwargs={'event': 'demo'} | Ném ngoại lệ Http404 | Đúng như kết quả mong đợi | Pass |
| V2-061-BB-03 | self.kwargs: P1; create_permission_required: P2; check(write): P1 | create_permission_required=None, write_permission_required='event.update', _check_permission('event.update')=True | kwargs={'event': 'demo'} | Trả về 'create' | Đúng như kết quả mong đợi | Pass |
| V2-061-BB-04 | self.kwargs: P1; create_permission_required: P2; check(write): P2 | create_permission_required=None, write_permission_required='event.update', _check_permission('event.update')=False | kwargs={'event': 'demo'} | Trả về 'view' | Đúng như kết quả mong đợi | Pass |
| V2-061-BB-05 | self.kwargs: P2 (có 'pk'); check(write): P1 | write_permission_required='event.update', _check_permission('event.update')=True | kwargs={'event': 'demo', 'pk': 1} | Trả về 'edit' | Đúng như kết quả mong đợi | Pass |
| V2-061-BB-06 | self.kwargs: P2 (có 'code'); check(write): P2 | write_permission_required='event.update', _check_permission('event.update')=False | kwargs={'event': 'demo', 'code': 'ABC123'} | Trả về 'view' | Đúng như kết quả mong đợi | Pass |
| V2-061-BB-07 | self.kwargs: P3 (None); check(write): P1 | write_permission_required='event.update', _check_permission('event.update')=True | kwargs=None | Trả về 'edit' | Đúng như kết quả mong đợi | Pass |
