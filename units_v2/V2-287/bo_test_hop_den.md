# Kiểm thử Hộp đen hợp nhất — V2-287 (`create_organiser_with_team`)

- **File nguồn:** `src/pretalx/event/domain/organiser.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_287_create_organiser_with_team.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số người dùng thêm vào nhóm (users) | Số lượng phần tử (bước nhảy 1) | 2 người dùng | 0 (biên dưới, không thể < 0), 1 (cận biên dưới), 2 (cận biên trên của 1) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Tên đơn vị tổ chức (name), Mã đường dẫn đơn vị (slug).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tên đơn vị tổ chức (name) | P1: Chuỗi tên hợp lệ vượt qua kiểm tra dữ liệu | P2: Chuỗi rỗng hoặc không hợp lệ (ném ValidationError) |
| Mã đường dẫn đơn vị (slug) | P1: Chuỗi mã hợp lệ vượt qua kiểm tra dữ liệu | P2: Chuỗi mã rỗng hoặc sai định dạng (ném ValidationError) |
| Danh sách người dùng (users) | P1: Danh sách có từ 1 người dùng trở lên; P2: Danh sách rỗng []; P3: Không truyền (mặc định None, kỳ vọng tạo nhóm rỗng) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-287-BB-01` | Phân hoạch | name: P1; slug: P1; users: P1 | Stub transaction.Atomic, Organiser, Team.objects.create | create_organiser_with_team(name='PyCon', slug='pycon', users=[u1, u2]) | Gọi full_clean(), save(), tạo team 'Team PyCon' với 3 quyền True, thêm u1, u2, trả về (organiser, team) | Đúng như kết quả mong đợi | **Pass** |
| `V2-287-BB-02` | Phân hoạch | name: P1; slug: P1; users: P2 | Stub transaction.Atomic, Organiser, Team.objects.create | create_organiser_with_team(name='PyCon', slug='pycon', users=[]) | Tạo organiser & team, team.members.add không được gọi, trả về (organiser, team) | Đúng như kết quả mong đợi | **Pass** |
| `V2-287-BB-03` | Phân hoạch | name: P1; slug: P1; users: P3 (None mặc định) | Stub transaction.Atomic, Organiser, Team.objects.create | create_organiser_with_team(name='PyCon', slug='pycon') | Mong đợi tạo organiser & team với 0 thành viên; thực tế ném TypeError: 'NoneType' object is not iterable [NGHI LỖI: tham số mặc định users=None không được kiểm tra trước vòng lặp for user in users] | XFAIL (NGHI LỖI: tham số mặc định users=None gây TypeError tại vòng lặp for user in users) | **XFAIL** |
| `V2-287-BB-07` | Phân hoạch | name: P2 (không hợp lệ); slug: P1; users: P2 | Stub transaction.Atomic, Organiser (full_clean ném ValidationError khi name rỗng), Team.objects.create | create_organiser_with_team(name='', slug='pycon', users=[]) | Ném ValidationError, không gọi organiser.save() và không tạo Team | Đúng như kết quả mong đợi | **Pass** |
| `V2-287-BB-08` | Phân hoạch | name: P1; slug: P2 (không hợp lệ); users: P2 | Stub transaction.Atomic, Organiser (full_clean ném ValidationError khi slug sai định dạng), Team.objects.create | create_organiser_with_team(name='PyCon', slug='invalid slug', users=[]) | Ném ValidationError, không gọi organiser.save() và không tạo Team | Đúng như kết quả mong đợi | **Pass** |
| `V2-287-BB-04` | Biên | len(users) == 0 (biên dưới, không thể < 0) | Stub transaction.Atomic, Organiser, Team.objects.create | users = [] | team.members.add gọi 0 lần; trả về (organiser, team) | Đúng như kết quả mong đợi | **Pass** |
| `V2-287-BB-05` | Cận biên | len(users) == 1 (cận biên dưới) | Stub transaction.Atomic, Organiser, Team.objects.create | users = [u1] | team.members.add gọi 1 lần với u1; trả về (organiser, team) | Đúng như kết quả mong đợi | **Pass** |
| `V2-287-BB-06` | Cận biên | len(users) == 2 (cận biên trên của 1) | Stub transaction.Atomic, Organiser, Team.objects.create | users = [u1, u2] | team.members.add gọi 2 lần lần lượt với u1, u2; trả về (organiser, team) | Đúng như kết quả mong đợi | **Pass** |
