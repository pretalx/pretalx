# Kiểm thử Hộp đen hợp nhất — V2-053 (`Command.handle`)

- **File nguồn:** `src/pretalx/common/management/commands/init.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_053_Command_handle.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Options['interactive'] | P1: True → hỏi qua prompt; P2: False → đọc biến môi trường | — |
| Biến môi trường (non-interactive) | P1: DJANGO_SUPERUSER_EMAIL, PRETALX_INIT_ORGANISER_NAME, PRETALX_INIT_ORGANISER_SLUG đều khác rỗng | P2: thiếu một biến; P3: biến = '' ; P4: thiếu DJANGO_SUPERUSER_PASSWORD |
| Create_organiser_with_team | P1: thành công | P2: ValidationError (slug trùng/không hợp lệ) |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-053-BB-01` | Phân hoạch | options['interactive']: P2; biến môi trường (non-interactive): P1; create_organiser_with_team: P1 | env đủ DJANGO_SUPERUSER_EMAIL, PRETALX_INIT_ORGANISER_NAME, PRETALX_INIT_ORGANISER_SLUG + DJANGO_SUPERUSER_PASSWORD; SITE_URL='https://pretalx.example.org' | call_command('init', '--no-input') | createsuperuser gọi với interactive=False; tạo Organiser slug theo env + team chứa user admin mới; stdout có 'Create your first event at https://pretalx.example.org/orga/event/new/' và URL team | Đúng như kết quả mong đợi | **Pass** |
| `V2-053-BB-02` | Phân hoạch | options['interactive']: P1; create_organiser_with_team: P1 | mock get_nonempty trả name 'Org', slug 'org'; mock createsuperuser; chưa có organiser 'org' | call_command('init') | stdout có 'You can abort this command at any time using C-c, and it will save no data.'; tạo organiser 'org' + team; in 'Now that this is done, you can:'; không SystemExit | Đúng như kết quả mong đợi | **Pass** |
| `V2-053-BB-03` | Phân hoạch | biến môi trường (non-interactive): P2 (email) | thiếu DJANGO_SUPERUSER_EMAIL (các biến khác đủ) | call_command('init', '--no-input') | stdout lỗi 'You must provide the environment variable DJANGO_SUPERUSER_EMAIL if you run this command in non-interactive mode.'; SystemExit(-1); không tạo user | Đúng như kết quả mong đợi | **Pass** |
| `V2-053-BB-04` | Phân hoạch | biến môi trường (non-interactive): P2 (name) | thiếu PRETALX_INIT_ORGANISER_NAME | call_command('init', '--no-input') | Thông báo nhắc PRETALX_INIT_ORGANISER_NAME; SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-053-BB-05` | Phân hoạch | biến môi trường (non-interactive): P2 (slug) | thiếu PRETALX_INIT_ORGANISER_SLUG | call_command('init', '--no-input') | Thông báo nhắc PRETALX_INIT_ORGANISER_SLUG; SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-053-BB-06` | Phân hoạch | biến môi trường (non-interactive): P3 | PRETALX_INIT_ORGANISER_SLUG='' (các biến khác đủ) | call_command('init', '--no-input') | Coi như thiếu: thông báo lỗi + SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-053-BB-07` | Phân hoạch | biến môi trường (non-interactive): P4 | đủ 3 biến nhưng thiếu DJANGO_SUPERUSER_PASSWORD | call_command('init', '--no-input') | Mong đợi báo thiếu DJANGO_SUPERUSER_PASSWORD và thoát -1 trước khi gọi createsuperuser; thực tế không kiểm tra [NGHI LỖI: required_env_vars lặp 'DJANGO_SUPERUSER_EMAIL' hai lần, có thể thiếu biến password] | Fail (NGHI LỖI: required_env_vars lặp 'DJANGO_SUPERUSER_EMAIL' hai lần, thiếu DJANGO_SUPERUSER_PASSWORD) | **Fail** |
| `V2-053-BB-08` | Phân hoạch | create_organiser_with_team: P2 (non-interactive) | env đủ, slug đã tồn tại | call_command('init', '--no-input') | stdout in từng message ValidationError dạng '  <message>'; SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-053-BB-09` | Phân hoạch | options['interactive']: P1; create_organiser_with_team: P2 (interactive) | mock get_nonempty trả name 'Org', slug lần 1 'dup' (trùng), lần 2 'org2'; mock createsuperuser | call_command('init') | in lỗi slug lần 1; lặp hỏi slug; tạo organiser 'org2'; không SystemExit | Đúng như kết quả mong đợi | **Pass** |
