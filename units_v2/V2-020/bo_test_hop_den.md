# Kiểm thử Hộp đen hợp nhất — V2-020 (`FormLoggingMixin.form_valid`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_020_FormLoggingMixin_form_valid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Skip_logging | P1: False; P2: True | — |
| _has_super (lớp cha có form_valid) | P1: có; P2: không -> _save_form | — |
| Self.object | P1: None; P2: đã tồn tại, có get_instance_data, _state.adding=False; P3: _state.adding=True; P4: không có get_instance_data | — |
| Action / permission_action | P1: create/update -> 'saved'; P2: delete -> 'deleted'; P3: khác/None -> không message | — |
| Form.has_changed() | P1: True; P2: False | — |
| Object.log_action | P1: có; P2: không | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-020-BB-01` | Phân hoạch | skip_logging: P2; _has_super (lớp cha có form_valid): P2 | View chỉ kế thừa FormLoggingMixin; form ModelForm hợp lệ; get_success_url='/ok/' | form_valid(form, skip_logging=True) | form.save() được gọi; self.object=form.instance; trả redirect 302 '/ok/'; không message, không log | Đúng như kết quả mong đợi | **Pass** |
| `V2-020-BB-02` | Phân hoạch | skip_logging: P1; _has_super (lớp cha có form_valid): P1; self.object: P2; action / permission_action: P1; form.has_changed(): P1; object.log_action: P1 | View kế thừa ModelFormMixin; self.object = Submission đã lưu title='A'; user orga; action='update' | form_valid(form) với form đổi title='B' | Trả kết quả super().form_valid(form); messages.success 'saved'; object.log_action('.update', person=user, orga=True, old_data={...title:'A'}, new_data={...title:'B'}); 1 ActivityLog mới | Đúng như kết quả mong đợi | **Pass** |
| `V2-020-BB-03` | Phân hoạch | skip_logging: P1; _has_super (lớp cha có form_valid): P2; self.object: P1; action / permission_action: P1; form.has_changed(): P1; object.log_action: P1 | View chỉ kế thừa FormLoggingMixin; self.object=None; action='create'; get_success_url='/ok/' | form_valid(form) với form tạo mới hợp lệ, has_changed=True | Không truy vấn đối tượng cũ; _save_form lưu và redirect '/ok/'; messages.success 'saved'; log_action('.create', person=user, orga=True) không có old_data/new_data | Đúng như kết quả mong đợi | **Pass** |
| `V2-020-BB-04` | Phân hoạch | skip_logging: P1; _has_super (lớp cha có form_valid): P1; self.object: P3; action / permission_action: P2; form.has_changed(): P2; object.log_action: P1 | View không có thuộc tính action, permission_action='delete'; self.object chưa lưu (_state.adding=True) | form_valid(form) với form không thay đổi | Không gọi objects.get(pk=...); messages.success với phrases.base.deleted; không gọi log_action | Đúng như kết quả mong đợi | **Pass** |
| `V2-020-BB-05` | Phân hoạch | skip_logging: P1; _has_super (lớp cha có form_valid): P1; self.object: P4; action / permission_action: P3; form.has_changed(): P1; object.log_action: P1 | action='detail' (không có trong messages); object có log_action nhưng không có get_instance_data | form_valid(form) với form thay đổi | Không có messages.success; log_action(get_log_action(), person=user, orga=True) không có old_data/new_data | Đúng như kết quả mong đợi | **Pass** |
| `V2-020-BB-06` | Phân hoạch | skip_logging: P1; _has_super (lớp cha có form_valid): P1; self.object: P2; action / permission_action: P1; form.has_changed(): P1; object.log_action: P2 | action='update'; object có get_instance_data nhưng không có thuộc tính log_action | form_valid(form) với form thay đổi | messages.success 'saved'; không ghi log; trả result bình thường | Đúng như kết quả mong đợi | **Pass** |
