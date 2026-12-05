# Bộ kiểm thử Hộp đen hợp nhất — V2-053 (`Command.handle`)

- **File nguồn:** `src/pretalx/common/management/commands/init.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_053_Command_handle.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `options['interactive']`, `biến môi trường (non-interactive)`, `create_organiser_with_team`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `options['interactive']` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True → hỏi qua prompt; P2: False → đọc biến môi trường | - | không có biên số – chỉ phân hoạch |
| `biến môi trường (non-interactive)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: DJANGO_SUPERUSER_EMAIL, PRETALX_INIT_ORGANISER_NAME, PRETALX_INIT_ORGANISER_SLUG đều khác rỗng | P2: thiếu một biến; P3: biến = '' ; P4: thiếu DJANGO_SUPERUSER_PASSWORD | không có biên số – chỉ phân hoạch |
| `create_organiser_with_team` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: thành công | P2: ValidationError (slug trùng/không hợp lệ) | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U104-BB-01` | Phân hoạch | options['interactive']: P2; biến môi trường (non-interactive): P1; create_organiser_with_team: P1 | env đủ DJANGO_SUPERUSER_EMAIL, PRETALX_INIT_ORGANISER_NAME, PRETALX_INIT_ORGANISER_SLUG + DJANGO_SUPERUSER_PASSWORD; SITE_URL='https://pretalx.example.org' | call_command('init', '--no-input') | createsuperuser gọi với interactive=False; tạo Organiser slug theo env + team chứa user admin mới; stdout có 'Create your first event at https://pretalx.example.org/orga/event/new/' và URL team | Đúng như kết quả mong đợi | **Pass** |
| `U104-BB-02` | Phân hoạch | options['interactive']: P1; create_organiser_with_team: P1 | mock get_nonempty trả name 'Org', slug 'org'; mock createsuperuser; chưa có organiser 'org' | call_command('init') | stdout có 'You can abort this command at any time using C-c, and it will save no data.'; tạo organiser 'org' + team; in 'Now that this is done, you can:'; không SystemExit | Đúng như kết quả mong đợi | **Pass** |
| `U104-BB-03` | Phân hoạch | biến môi trường (non-interactive): P2 (email) | thiếu DJANGO_SUPERUSER_EMAIL (các biến khác đủ) | call_command('init', '--no-input') | stdout lỗi 'You must provide the environment variable DJANGO_SUPERUSER_EMAIL if you run this command in non-interactive mode.'; SystemExit(-1); không tạo user | Đúng như kết quả mong đợi | **Pass** |
| `U104-BB-04` | Phân hoạch | biến môi trường (non-interactive): P2 (name) | thiếu PRETALX_INIT_ORGANISER_NAME | call_command('init', '--no-input') | Thông báo nhắc PRETALX_INIT_ORGANISER_NAME; SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
| `U104-BB-05` | Phân hoạch | biến môi trường (non-interactive): P2 (slug) | thiếu PRETALX_INIT_ORGANISER_SLUG | call_command('init', '--no-input') | Thông báo nhắc PRETALX_INIT_ORGANISER_SLUG; SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
| `U104-BB-06` | Phân hoạch | biến môi trường (non-interactive): P3 | PRETALX_INIT_ORGANISER_SLUG='' (các biến khác đủ) | call_command('init', '--no-input') | Coi như thiếu: thông báo lỗi + SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
| `U104-BB-07` | Phân hoạch | biến môi trường (non-interactive): P4 | đủ 3 biến nhưng thiếu DJANGO_SUPERUSER_PASSWORD | call_command('init', '--no-input') | Mong đợi báo thiếu DJANGO_SUPERUSER_PASSWORD và thoát -1 trước khi gọi createsuperuser; thực tế không kiểm tra [NGHI LỖI: required_env_vars lặp 'DJANGO_SUPERUSER_EMAIL' hai lần, có thể thiếu biến password] | XFAIL (NGHI LỖI: required_env_vars lặp 'DJANGO_SUPERUSER_EMAIL' hai lần, thiếu DJANGO_SUPERUSER_PASSWORD) | **XFAIL** |
| `U104-BB-08` | Phân hoạch | create_organiser_with_team: P2 (non-interactive) | env đủ, slug đã tồn tại | call_command('init', '--no-input') | stdout in từng message ValidationError dạng '  <message>'; SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
| `U104-BB-09` | Phân hoạch | options['interactive']: P1; create_organiser_with_team: P2 (interactive) | mock get_nonempty trả name 'Org', slug lần 1 'dup' (trùng), lần 2 'org2'; mock createsuperuser | call_command('init') | in lỗi slug lần 1; lặp hỏi slug; tạo organiser 'org2'; không SystemExit | Đúng như kết quả mong đợi | **Pass** |
