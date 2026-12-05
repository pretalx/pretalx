# U062 · `FormLoggingMixin.form_valid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 134–168)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U062_FormLoggingMixin_form_valid.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `skip_logging`, `Input [self, form, skip_logging] → _has_super (lớp cha có form_valid)`, `self.object`, `Input [self, form, skip_logging] → action / permission_action`, `form.has_changed()`, `object.log_action`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| skip_logging | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| Input [self, form, skip_logging] → _has_super (lớp cha có form_valid) | P1: có; P2: không -> _save_form | - | không có biên số – chỉ phân hoạch |
| self.object | P1: None; P2: đã tồn tại, có get_instance_data, _state.adding=False; P3: _state.adding=True; P4: không có get_instance_data | - | không có biên số – chỉ phân hoạch |
| Input [self, form, skip_logging] → action / permission_action | P1: create/update -> 'saved'; P2: delete -> 'deleted'; P3: khác/None -> không message | - | không có biên số – chỉ phân hoạch |
| form.has_changed() | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| object.log_action | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U062-BB-01 | skip_logging: P2; _has_super (lớp cha có form_valid): P2 | View chỉ kế thừa FormLoggingMixin; form ModelForm hợp lệ; get_success_url='/ok/' | form_valid(form, skip_logging=True) | form.save() được gọi; self.object=form.instance; trả redirect 302 '/ok/'; không message, không log | Đúng như kết quả mong đợi | Pass |
| U062-BB-02 | skip_logging: P1; _has_super (lớp cha có form_valid): P1; self.object: P2; action / permission_action: P1; form.has_changed(): P1; object.log_action: P1 | View kế thừa ModelFormMixin; self.object = Submission đã lưu title='A'; user orga; action='update' | form_valid(form) với form đổi title='B' | Trả kết quả super().form_valid(form); messages.success 'saved'; object.log_action('.update', person=user, orga=True, old_data={...title:'A'}, new_data={...title:'B'}); 1 ActivityLog mới | Đúng như kết quả mong đợi | Pass |
| U062-BB-03 | skip_logging: P1; _has_super (lớp cha có form_valid): P2; self.object: P1; action / permission_action: P1; form.has_changed(): P1; object.log_action: P1 | View chỉ kế thừa FormLoggingMixin; self.object=None; action='create'; get_success_url='/ok/' | form_valid(form) với form tạo mới hợp lệ, has_changed=True | Không truy vấn đối tượng cũ; _save_form lưu và redirect '/ok/'; messages.success 'saved'; log_action('.create', person=user, orga=True) không có old_data/new_data | Đúng như kết quả mong đợi | Pass |
| U062-BB-04 | skip_logging: P1; _has_super (lớp cha có form_valid): P1; self.object: P3; action / permission_action: P2; form.has_changed(): P2; object.log_action: P1 | View không có thuộc tính action, permission_action='delete'; self.object chưa lưu (_state.adding=True) | form_valid(form) với form không thay đổi | Không gọi objects.get(pk=...); messages.success với phrases.base.deleted; không gọi log_action | Đúng như kết quả mong đợi | Pass |
| U062-BB-05 | skip_logging: P1; _has_super (lớp cha có form_valid): P1; self.object: P4; action / permission_action: P3; form.has_changed(): P1; object.log_action: P1 | action='detail' (không có trong messages); object có log_action nhưng không có get_instance_data | form_valid(form) với form thay đổi | Không có messages.success; log_action(get_log_action(), person=user, orga=True) không có old_data/new_data | Đúng như kết quả mong đợi | Pass |
| U062-BB-06 | skip_logging: P1; _has_super (lớp cha có form_valid): P1; self.object: P2; action / permission_action: P1; form.has_changed(): P1; object.log_action: P2 | action='update'; object có get_instance_data nhưng không có thuộc tính log_action | form_valid(form) với form thay đổi | messages.success 'saved'; không ghi log; trả result bình thường | Đúng như kết quả mong đợi | Pass |
