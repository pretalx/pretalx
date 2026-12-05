# Bộ kiểm thử Hộp đen hợp nhất — V2-020 (`FormLoggingMixin.form_valid`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_020_FormLoggingMixin_form_valid.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `skip_logging`, `Input [self, form, skip_logging] → _has_super (lớp cha có form_valid)`, `self.object`, `Input [self, form, skip_logging] → action / permission_action`, `form.has_changed()`, `object.log_action`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `skip_logging` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| `Input [self, form, skip_logging] → _has_super (lớp cha có form_valid)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có; P2: không -> _save_form | - | không có biên số – chỉ phân hoạch |
| `self.object` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None; P2: đã tồn tại, có get_instance_data, _state.adding=False; P3: _state.adding=True; P4: không có get_instance_data | - | không có biên số – chỉ phân hoạch |
| `Input [self, form, skip_logging] → action / permission_action` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: create/update -> 'saved'; P2: delete -> 'deleted'; P3: khác/None -> không message | - | không có biên số – chỉ phân hoạch |
| `form.has_changed()` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| `object.log_action` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U062-BB-01` | Phân hoạch | skip_logging: P2; _has_super (lớp cha có form_valid): P2 | View chỉ kế thừa FormLoggingMixin; form ModelForm hợp lệ; get_success_url='/ok/' | form_valid(form, skip_logging=True) | form.save() được gọi; self.object=form.instance; trả redirect 302 '/ok/'; không message, không log | Đúng như kết quả mong đợi | **Pass** |
| `U062-BB-02` | Phân hoạch | skip_logging: P1; _has_super (lớp cha có form_valid): P1; self.object: P2; action / permission_action: P1; form.has_changed(): P1; object.log_action: P1 | View kế thừa ModelFormMixin; self.object = Submission đã lưu title='A'; user orga; action='update' | form_valid(form) với form đổi title='B' | Trả kết quả super().form_valid(form); messages.success 'saved'; object.log_action('.update', person=user, orga=True, old_data={...title:'A'}, new_data={...title:'B'}); 1 ActivityLog mới | Đúng như kết quả mong đợi | **Pass** |
| `U062-BB-03` | Phân hoạch | skip_logging: P1; _has_super (lớp cha có form_valid): P2; self.object: P1; action / permission_action: P1; form.has_changed(): P1; object.log_action: P1 | View chỉ kế thừa FormLoggingMixin; self.object=None; action='create'; get_success_url='/ok/' | form_valid(form) với form tạo mới hợp lệ, has_changed=True | Không truy vấn đối tượng cũ; _save_form lưu và redirect '/ok/'; messages.success 'saved'; log_action('.create', person=user, orga=True) không có old_data/new_data | Đúng như kết quả mong đợi | **Pass** |
| `U062-BB-04` | Phân hoạch | skip_logging: P1; _has_super (lớp cha có form_valid): P1; self.object: P3; action / permission_action: P2; form.has_changed(): P2; object.log_action: P1 | View không có thuộc tính action, permission_action='delete'; self.object chưa lưu (_state.adding=True) | form_valid(form) với form không thay đổi | Không gọi objects.get(pk=...); messages.success với phrases.base.deleted; không gọi log_action | Đúng như kết quả mong đợi | **Pass** |
| `U062-BB-05` | Phân hoạch | skip_logging: P1; _has_super (lớp cha có form_valid): P1; self.object: P4; action / permission_action: P3; form.has_changed(): P1; object.log_action: P1 | action='detail' (không có trong messages); object có log_action nhưng không có get_instance_data | form_valid(form) với form thay đổi | Không có messages.success; log_action(get_log_action(), person=user, orga=True) không có old_data/new_data | Đúng như kết quả mong đợi | **Pass** |
| `U062-BB-06` | Phân hoạch | skip_logging: P1; _has_super (lớp cha có form_valid): P1; self.object: P2; action / permission_action: P1; form.has_changed(): P1; object.log_action: P2 | action='update'; object có get_instance_data nhưng không có thuộc tính log_action | form_valid(form) với form thay đổi | messages.success 'saved'; không ghi log; trả result bình thường | Đúng như kết quả mong đợi | **Pass** |
