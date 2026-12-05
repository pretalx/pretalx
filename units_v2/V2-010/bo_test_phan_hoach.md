# U032 · `LogMixin.log_action` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 71–120)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U032_LogMixin_log_action.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `old_data/new_data`, `self._state.adding / self.pk`, `action`, `data`, `person/orga/content_object`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`old_data/new_data`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self._state.adding / self.pk | P1: đã lưu, pk int | P2: adding=True → None; P3: pk không phải int (None/UUID) → None | không có biên số – chỉ phân hoạch |
| action | P1: tuyệt đối 'pretalx.x.y'; P2: bắt đầu '.' và có log_prefix → ghép | P3: bắt đầu '.' và log_prefix None → None | không có biên số – chỉ phân hoạch |
| old_data/new_data | P1: cả hai None → không tính changes; P2: khác nhau → data['changes']; P3: giống nhau + data None → None | - | số changes: 0, 1 |
| data | P1: None/{}; P2: dict; P3: dict có khóa nhạy cảm → che '********' (nếu truthy) | P4: không phải dict → TypeError | không có biên số – chỉ phân hoạch |
| person/orga/content_object | P1: mặc định; P2: truyền giá trị | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U032-BB-01 | self._state.adding / self.pk: P1; action: P2; old_data/new_data: P1; data: P1; person/orga/content_object: P1 | Submission đã lưu, log_prefix='pretalx.submission' | sub.log_action('.update') | Tạo ActivityLog action_type='pretalx.submission.update', content_object=sub, person=None, data=None, is_orga_action=False | Đúng như kết quả mong đợi | Pass |
| U032-BB-02 | self._state.adding / self.pk: P1; action: P1; old_data/new_data: P2; data: P2; person/orga/content_object: P2 | Submission đã lưu; user U | sub.log_action('pretalx.submission.update', data={'note':'x'}, old_data={'title':'A'}, new_data={'title':'B'}, person=U, orga=True) | ActivityLog action_type='pretalx.submission.update', person=U, is_orga_action=True, event=sub.event, data=={'note':'x','changes':{'title':{'old':'A','new':'B'}}} | Đúng như kết quả mong đợi | Pass |
| U032-BB-03 | self._state.adding / self.pk: P1; action: P1; old_data/new_data: P1; data: P3; person/orga/content_object: P2 | Submission đã lưu; Review R | d={'api_key':'abc','password':''}; sub.log_action('pretalx.review.create', data=d, content_object=R) | ActivityLog.content_object==R; ActivityLog.data=={'api_key':'********','password':''}; lưu ý dict d của caller cũng bị sửa tại chỗ [NGHI LỖI: thay đổi đối số đầu vào của caller] | XFAIL (NGHI LỖI: thay đổi đối số đầu vào của caller) | XFAIL |
| U032-BB-04 | self._state.adding / self.pk: P2 | Submission chưa lưu (_state.adding=True) | sub.log_action('pretalx.submission.create') | Trả về None; không tạo ActivityLog | Đúng như kết quả mong đợi | Pass |
| U032-BB-05 | self._state.adding / self.pk: P3 | đối tượng có pk='abc' (không int), adding=False | obj.log_action('x.y') | Trả về None; không tạo ActivityLog | Đúng như kết quả mong đợi | Pass |
| U032-BB-06 | action: P3 | model đã lưu có log_prefix=None | obj.log_action('.update') | Trả về None; không tạo log | Đúng như kết quả mong đợi | Pass |
| U032-BB-07 | data: P4 | Submission đã lưu | sub.log_action('.update', data=['x']) | TypeError "Logged data should always be a dictionary, not <class 'list'>." | Đúng như kết quả mong đợi | Pass |
