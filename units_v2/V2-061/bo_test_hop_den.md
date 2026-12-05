# Bộ kiểm thử Hộp đen hợp nhất — V2-061 (`PermissionRequired.permission_action`)

- **File nguồn:** `src/pretalx/common/views/mixins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_061_PermissionRequired_permission_action.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.kwargs` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số khóa không phải pk/code trong kwargs: 0 ({}) và 1 ({'event': 'demo'}).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.create_permission_required`, `self._check_permission(create_perm)`, `self._check_permission(write_perm)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.kwargs` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: khác rỗng và không chứa 'pk', 'code' → nhánh tạo mới; P2: chứa 'pk' hoặc 'code' → nhánh sửa/xem; P3: rỗng hoặc None → nhánh sửa/xem | - | số khóa không phải pk/code trong kwargs: 0 ({}) và 1 ({'event': 'demo'}) |
| `self.create_permission_required` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: chuỗi quyền khác rỗng; P2: None / chuỗi rỗng | - | Không có biên số – chỉ phân hoạch |
| `self._check_permission(create_perm)` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True → 'create'; P2: False → Http404 | - | Không có biên số – chỉ phân hoạch |
| `self._check_permission(write_perm)` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True → 'create' hoặc 'edit'; P2: False → 'view' | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-061-BB-01` | Phân hoạch | self.kwargs: P1; create_permission_required: P1; check(create): P1 | create_permission_required='event.create', _check_permission('event.create')=True | kwargs={'event': 'demo'} | Trả về 'create' | Đúng như kết quả mong đợi | **Pass** |
| `V2-061-BB-02` | Phân hoạch | self.kwargs: P1; create_permission_required: P1; check(create): P2 | create_permission_required='event.create', _check_permission('event.create')=False | kwargs={'event': 'demo'} | Ném ngoại lệ Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-061-BB-03` | Phân hoạch | self.kwargs: P1; create_permission_required: P2; check(write): P1 | create_permission_required=None, write_permission_required='event.update', _check_permission('event.update')=True | kwargs={'event': 'demo'} | Trả về 'create' | Đúng như kết quả mong đợi | **Pass** |
| `V2-061-BB-04` | Phân hoạch | self.kwargs: P1; create_permission_required: P2; check(write): P2 | create_permission_required=None, write_permission_required='event.update', _check_permission('event.update')=False | kwargs={'event': 'demo'} | Trả về 'view' | Đúng như kết quả mong đợi | **Pass** |
| `V2-061-BB-05` | Phân hoạch | self.kwargs: P2 (có 'pk'); check(write): P1 | write_permission_required='event.update', _check_permission('event.update')=True | kwargs={'event': 'demo', 'pk': 1} | Trả về 'edit' | Đúng như kết quả mong đợi | **Pass** |
| `V2-061-BB-06` | Phân hoạch | self.kwargs: P2 (có 'code'); check(write): P2 | write_permission_required='event.update', _check_permission('event.update')=False | kwargs={'event': 'demo', 'code': 'ABC123'} | Trả về 'view' | Đúng như kết quả mong đợi | **Pass** |
| `V2-061-BB-07` | Phân hoạch | self.kwargs: P3 (None); check(write): P1 | write_permission_required='event.update', _check_permission('event.update')=True | kwargs=None | Trả về 'edit' | Đúng như kết quả mong đợi | **Pass** |
| `V2-061-BB-08` | Biên | len(self.kwargs) == 0 (rỗng, falsy) | create_permission_required=None, write_permission_required='event.update', _check_permission('event.update')=True | kwargs={} | Trả về 'edit' | Đúng như kết quả mong đợi | **Pass** |
| `V2-061-BB-09` | Cận biên | len(self.kwargs) == 1 (khác rỗng, không chứa pk/code) | create_permission_required=None, write_permission_required='event.update', _check_permission('event.update')=True | kwargs={'event': 'demo'} | Trả về 'create' | Đúng như kết quả mong đợi | **Pass** |
