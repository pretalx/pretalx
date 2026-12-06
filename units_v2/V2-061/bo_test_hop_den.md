# Kiểm thử Hộp đen hợp nhất — V2-061 (`PermissionRequired.permission_action`)

- **File nguồn:** `src/pretalx/common/views/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_061_PermissionRequired_permission_action.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số tham số URL (self.kwargs) | Số lượng phần tử (bước nhảy 1) | 1 tham số | 0, 1 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Quyền tạo mới yêu cầu (create_permission_required), Kết quả kiểm tra quyền tạo (_check_permission(create_perm)), Kết quả kiểm tra quyền ghi (_check_permission(write_perm)).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tham số URL (self.kwargs) | P1: khác rỗng và không chứa khóa 'pk' hay 'code' → nhánh tạo mới; P2: chứa khóa 'pk' hoặc 'code' → nhánh sửa hoặc xem; P3: rỗng hoặc None → nhánh sửa hoặc xem | — |
| Quyền tạo mới yêu cầu (create_permission_required) | P1: chuỗi tên quyền khác rỗng; P2: None hoặc chuỗi rỗng | — |
| Kết quả kiểm tra quyền tạo (_check_permission(create_perm)) | P1: True → 'create'; P2: False → ném Http404 | — |
| Kết quả kiểm tra quyền ghi (_check_permission(write_perm)) | P1: True → 'create' hoặc 'edit'; P2: False → 'view' | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-061-BB-01` | Phân hoạch | self.kwargs: P1; create_permission_required: P1; check(create): P1 | create_permission_required='event.create', _check_permission('event.create')=True | kwargs={'event': 'demo'} | Trả về 'create' | Đúng như kết quả mong đợi | **Pass** |
| `V2-061-BB-02` | Phân hoạch | self.kwargs: P1; create_permission_required: P1; check(create): P2 | create_permission_required='event.create', _check_permission('event.create')=False | kwargs={'event': 'demo'} | Ném ngoại lệ Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-061-BB-03` | Phân hoạch | self.kwargs: P1; create_permission_required: P2; check(write): P1 | create_permission_required=None, write_permission_required='event.update', _check_permission('event.update')=True | kwargs={'event': 'demo'} | Trả về 'create' | Đúng như kết quả mong đợi | **Pass** |
| `V2-061-BB-04` | Phân hoạch | self.kwargs: P1; create_permission_required: P2; check(write): P2 | create_permission_required=None, write_permission_required='event.update', _check_permission('event.update')=False | kwargs={'event': 'demo'} | Trả về 'view' | Đúng như kết quả mong đợi | **Pass** |
| `V2-061-BB-05` | Phân hoạch | self.kwargs: P2 (có 'pk'); check(write): P1 | write_permission_required='event.update', _check_permission('event.update')=True | kwargs={'event': 'demo', 'pk': 1} | Trả về 'edit' | Đúng như kết quả mong đợi | **Pass** |
| `V2-061-BB-06` | Phân hoạch | self.kwargs: P2 (có 'code'); check(write): P2 | write_permission_required='event.update', _check_permission('event.update')=False | kwargs={'event': 'demo', 'code': 'ABC123'} | Trả về 'view' | Đúng như kết quả mong đợi | **Pass** |
| `V2-061-BB-07` | Phân hoạch | self.kwargs: P3 (None); check(write): P1 | write_permission_required='event.update', _check_permission('event.update')=True | kwargs=None | Trả về 'edit' | Đúng như kết quả mong đợi | **Pass** |
| `V2-061-BB-08` | Biên | Số tham số URL = 0 ({}) | create_permission_required=None, write_permission_required='event.update', _check_permission('event.update')=True | kwargs={} | Trả về 'edit' | Đúng như kết quả mong đợi | **Pass** |
| `V2-061-BB-09` | Cận biên | Số tham số URL = 1 (không chứa pk hoặc code) | create_permission_required=None, write_permission_required='event.update', _check_permission('event.update')=True | kwargs={'event': 'demo'} | Trả về 'create' | Đúng như kết quả mong đợi | **Pass** |
