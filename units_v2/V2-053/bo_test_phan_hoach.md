# U104 · `Command.handle` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/management/commands/init.py` (dòng 56–128)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U104_Command_handle.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `options['interactive']`, `biến môi trường (non-interactive)`, `create_organiser_with_team`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| options['interactive'] | P1: True → hỏi qua prompt; P2: False → đọc biến môi trường | - | không có biên số – chỉ phân hoạch |
| biến môi trường (non-interactive) | P1: DJANGO_SUPERUSER_EMAIL, PRETALX_INIT_ORGANISER_NAME, PRETALX_INIT_ORGANISER_SLUG đều khác rỗng | P2: thiếu một biến; P3: biến = '' ; P4: thiếu DJANGO_SUPERUSER_PASSWORD | không có biên số – chỉ phân hoạch |
| create_organiser_with_team | P1: thành công | P2: ValidationError (slug trùng/không hợp lệ) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U104-BB-01 | options['interactive']: P2; biến môi trường (non-interactive): P1; create_organiser_with_team: P1 | env đủ DJANGO_SUPERUSER_EMAIL, PRETALX_INIT_ORGANISER_NAME, PRETALX_INIT_ORGANISER_SLUG + DJANGO_SUPERUSER_PASSWORD; SITE_URL='https://pretalx.example.org' | call_command('init', '--no-input') | createsuperuser gọi với interactive=False; tạo Organiser slug theo env + team chứa user admin mới; stdout có 'Create your first event at https://pretalx.example.org/orga/event/new/' và URL team | Đúng như kết quả mong đợi | Pass |
| U104-BB-02 | options['interactive']: P1; create_organiser_with_team: P1 | mock get_nonempty trả name 'Org', slug 'org'; mock createsuperuser; chưa có organiser 'org' | call_command('init') | stdout có 'You can abort this command at any time using C-c, and it will save no data.'; tạo organiser 'org' + team; in 'Now that this is done, you can:'; không SystemExit | Đúng như kết quả mong đợi | Pass |
| U104-BB-03 | biến môi trường (non-interactive): P2 (email) | thiếu DJANGO_SUPERUSER_EMAIL (các biến khác đủ) | call_command('init', '--no-input') | stdout lỗi 'You must provide the environment variable DJANGO_SUPERUSER_EMAIL if you run this command in non-interactive mode.'; SystemExit(-1); không tạo user | Đúng như kết quả mong đợi | Pass |
| U104-BB-04 | biến môi trường (non-interactive): P2 (name) | thiếu PRETALX_INIT_ORGANISER_NAME | call_command('init', '--no-input') | Thông báo nhắc PRETALX_INIT_ORGANISER_NAME; SystemExit(-1) | Đúng như kết quả mong đợi | Pass |
| U104-BB-05 | biến môi trường (non-interactive): P2 (slug) | thiếu PRETALX_INIT_ORGANISER_SLUG | call_command('init', '--no-input') | Thông báo nhắc PRETALX_INIT_ORGANISER_SLUG; SystemExit(-1) | Đúng như kết quả mong đợi | Pass |
| U104-BB-06 | biến môi trường (non-interactive): P3 | PRETALX_INIT_ORGANISER_SLUG='' (các biến khác đủ) | call_command('init', '--no-input') | Coi như thiếu: thông báo lỗi + SystemExit(-1) | Đúng như kết quả mong đợi | Pass |
| U104-BB-07 | biến môi trường (non-interactive): P4 | đủ 3 biến nhưng thiếu DJANGO_SUPERUSER_PASSWORD | call_command('init', '--no-input') | Mong đợi báo thiếu DJANGO_SUPERUSER_PASSWORD và thoát -1 trước khi gọi createsuperuser; thực tế không kiểm tra [NGHI LỖI: required_env_vars lặp 'DJANGO_SUPERUSER_EMAIL' hai lần, có thể thiếu biến password] | XFAIL (NGHI LỖI: required_env_vars lặp 'DJANGO_SUPERUSER_EMAIL' hai lần, thiếu DJANGO_SUPERUSER_PASSWORD) | XFAIL |
| U104-BB-08 | create_organiser_with_team: P2 (non-interactive) | env đủ, slug đã tồn tại | call_command('init', '--no-input') | stdout in từng message ValidationError dạng '  <message>'; SystemExit(-1) | Đúng như kết quả mong đợi | Pass |
| U104-BB-09 | options['interactive']: P1; create_organiser_with_team: P2 (interactive) | mock get_nonempty trả name 'Org', slug lần 1 'dup' (trùng), lần 2 'org2'; mock createsuperuser | call_command('init') | in lỗi slug lần 1; lặp hỏi slug; tạo organiser 'org2'; không SystemExit | Đúng như kết quả mong đợi | Pass |
