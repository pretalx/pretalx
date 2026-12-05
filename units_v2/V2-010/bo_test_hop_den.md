# Kiểm thử Hộp đen hợp nhất — V2-010 (`LogMixin.log_action`)

- **File nguồn:** `src/pretalx/common/models/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_010_LogMixin_log_action.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Old_data/new_data | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số changes: 0, 1 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Self._state.adding / self.pk, Action, Data, Person/orga/content_object.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self._state.adding / self.pk | P1: đã lưu, pk int | P2: adding=True → None; P3: pk không phải int (None/UUID) → None |
| Action | P1: tuyệt đối 'pretalx.x.y'; P2: bắt đầu '.' và có log_prefix → ghép | P3: bắt đầu '.' và log_prefix None → None |
| Old_data/new_data | P1: cả hai None → không tính changes; P2: khác nhau → data['changes']; P3: giống nhau + data None → None | — |
| Data | P1: None/{}; P2: dict; P3: dict có khóa nhạy cảm → che '********' (nếu truthy) | P4: không phải dict → TypeError |
| Person/orga/content_object | P1: mặc định; P2: truyền giá trị | — |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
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
