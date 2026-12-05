# Bộ kiểm thử Hộp đen hợp nhất — V2-010 (`LogMixin.log_action`)

- **File nguồn:** `src/pretalx/common/models/mixins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_010_LogMixin_log_action.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `old_data/new_data` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số changes: 0, 1.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self._state.adding / self.pk`, `action`, `data`, `person/orga/content_object`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self._state.adding / self.pk` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: đã lưu, pk int | P2: adding=True → None; P3: pk không phải int (None/UUID) → None | Không có biên số – chỉ phân hoạch |
| `action` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: tuyệt đối 'pretalx.x.y'; P2: bắt đầu '.' và có log_prefix → ghép | P3: bắt đầu '.' và log_prefix None → None | Không có biên số – chỉ phân hoạch |
| `old_data/new_data` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: cả hai None → không tính changes; P2: khác nhau → data['changes']; P3: giống nhau + data None → None | - | số changes: 0, 1 |
| `data` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None/{}; P2: dict; P3: dict có khóa nhạy cảm → che '********' (nếu truthy) | P4: không phải dict → TypeError | Không có biên số – chỉ phân hoạch |
| `person/orga/content_object` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: mặc định; P2: truyền giá trị | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U032-BB-01` | Phân hoạch | self._state.adding / self.pk: P1; action: P2; old_data/new_data: P1; data: P1; person/orga/content_object: P1 | Submission đã lưu, log_prefix='pretalx.submission' | sub.log_action('.update') | Tạo ActivityLog action_type='pretalx.submission.update', content_object=sub, person=None, data=None, is_orga_action=False | Đúng như kết quả mong đợi | **Pass** |
| `U032-BB-02` | Phân hoạch | self._state.adding / self.pk: P1; action: P1; old_data/new_data: P2; data: P2; person/orga/content_object: P2 | Submission đã lưu; user U | sub.log_action('pretalx.submission.update', data={'note':'x'}, old_data={'title':'A'}, new_data={'title':'B'}, person=U, orga=True) | ActivityLog action_type='pretalx.submission.update', person=U, is_orga_action=True, event=sub.event, data=={'note':'x','changes':{'title':{'old':'A','new':'B'}}} | Đúng như kết quả mong đợi | **Pass** |
| `U032-BB-03` | Phân hoạch | self._state.adding / self.pk: P1; action: P1; old_data/new_data: P1; data: P3; person/orga/content_object: P2 | Submission đã lưu; Review R | d={'api_key':'abc','password':''}; sub.log_action('pretalx.review.create', data=d, content_object=R) | ActivityLog.content_object==R; ActivityLog.data=={'api_key':'********','password':''}; lưu ý dict d của caller cũng bị sửa tại chỗ [NGHI LỖI: thay đổi đối số đầu vào của caller] | XFAIL (NGHI LỖI: thay đổi đối số đầu vào của caller) | **XFAIL** |
| `U032-BB-04` | Phân hoạch | self._state.adding / self.pk: P2 | Submission chưa lưu (_state.adding=True) | sub.log_action('pretalx.submission.create') | Trả về None; không tạo ActivityLog | Đúng như kết quả mong đợi | **Pass** |
| `U032-BB-05` | Phân hoạch | self._state.adding / self.pk: P3 | đối tượng có pk='abc' (không int), adding=False | obj.log_action('x.y') | Trả về None; không tạo ActivityLog | Đúng như kết quả mong đợi | **Pass** |
| `U032-BB-06` | Phân hoạch | action: P3 | model đã lưu có log_prefix=None | obj.log_action('.update') | Trả về None; không tạo log | Đúng như kết quả mong đợi | **Pass** |
| `U032-BB-07` | Phân hoạch | data: P4 | Submission đã lưu | sub.log_action('.update', data=['x']) | TypeError "Logged data should always be a dictionary, not <class 'list'>." | Đúng như kết quả mong đợi | **Pass** |
| `U032-BB-08` | Biên | old_data/new_data: P3 / số changes = 0; data: P1 (None) | Submission đã lưu | sub.log_action('.update', old_data={'title':'A'}, new_data={'title':'A'}) | Trả về None; không tạo log | Đúng như kết quả mong đợi | **Pass** |
| `U032-BB-09` | Biên | old_data/new_data: số changes = 0; data: P2 | Submission đã lưu | sub.log_action('.update', data={'note':'x'}, old_data={'t':'A'}, new_data={'t':'A'}) | Tạo log với data=={'note':'x'} (không có khóa 'changes') | Đúng như kết quả mong đợi | **Pass** |
| `U032-BB-10` | Cận biên | old_data/new_data: số changes = 1 | Submission đã lưu | sub.log_action('.update', old_data={'title':'A'}, new_data={'title':'B'}) | ActivityLog.data=={'changes':{'title':{'old':'A','new':'B'}}} | Đúng như kết quả mong đợi | **Pass** |
