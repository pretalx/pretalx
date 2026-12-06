# Kiểm thử Hộp đen hợp nhất — V2-001 (`copy_event_data`)

- **File nguồn:** `src/pretalx/event/domain/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_001_copy_event_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`), với ngày bắt đầu sự kiện nguồn cố định ở `2026-06-10`.

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Ngày bắt đầu sự kiện đích | Ngày (bước nhảy 1 ngày) | 2026-07-10 | 2026-06-09 (cận dưới, lệch -1 ngày), 2026-06-10 (biên cùng ngày nguồn, lệch 0), 2026-06-11 (cận trên, lệch +1 ngày) |

*Các biến còn lại chỉ là Bật/Tắt, danh sách không có ngưỡng số hoặc trạng thái rời rạc, nên giữ cố định ở mức bình thường khi thử biên:* Danh sách thuộc tính bỏ qua, Danh sách nhóm quản trị, Phòng hiện có của sự kiện đích, Trạng thái hiển thị phòng của sự kiện nguồn, Giá trị cài đặt của sự kiện nguồn, Mốc thời gian giai đoạn đánh giá của nguồn, Loại bài mặc định của sự kiện nguồn, Cờ mẫu thư tự tạo của sự kiện nguồn.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Ngày bắt đầu sự kiện đích | P1: Bằng ngày bắt đầu sự kiện nguồn; P2: Sau ngày bắt đầu sự kiện nguồn; P3: Trước ngày bắt đầu sự kiện nguồn | — |
| Danh sách thuộc tính bỏ qua (skip_attributes) | P1: Trống hoặc rỗng (chép đủ 14 thuộc tính); P2: Chứa tên thuộc tính hợp lệ; P3: Chứa tên không thuộc danh sách (bỏ qua) | — |
| Danh sách nhóm quản trị (teams) | P1: Rỗng; P2: Có nhóm giới hạn chủ đề thuộc sự kiện nguồn; P3: Có nhóm giới hạn chủ đề thuộc sự kiện khác | — |
| Phòng hiện có của sự kiện đích | P1: Chưa có phòng (chép phòng hiển thị từ nguồn); P2: Đã có phòng (không chép) | — |
| Trạng thái hiển thị phòng của sự kiện nguồn | P1: Phòng hiển thị (được chép); P2: Phòng bị ẩn (không chép) | — |
| Giá trị cài đặt của sự kiện nguồn | P1: Giá trị thông thường (được chép); P2: Bắt đầu bằng 'file://' (bỏ qua) | — |
| Mốc thời gian giai đoạn đánh giá của nguồn | P1: Để trống (None); P2: Có ngày giờ cụ thể (dời theo độ lệch ngày) | — |
| Loại bài mặc định của sự kiện nguồn | P1: Thuộc danh sách loại bài của nguồn (thay loại mặc định của đích) | — |
| Cờ mẫu thư tự tạo của sự kiện nguồn | P1: Mẫu thư thủ công (được chép); P2: Mẫu thư tự tạo (không chép) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-001-BB-01` | Phân hoạch | Ngày bắt đầu sự kiện đích: P1; skip_attributes: P1; teams: P1; Phòng đích: P1; Phòng nguồn: P1; Cài đặt nguồn: P1; Mốc giai đoạn đánh giá: P2; Loại bài mặc định: P1; Cờ mẫu thư tự tạo: P1 | source.date_from = 2026-06-10; event mới cùng date_from với source, chưa có room; source có locale='de', primary_color='#123456', 1 extra_link, 1 track, 1 tag, 1 room visible có availability 2026-06-10 09:00–17:00, setting 'foo'='bar', review_phase start=2026-05-01 end=2026-05-10 is_active=True, 2 submission_type (Talk=default, Workshop), 1 mail template is_auto_created=False | skip_attributes=None, teams=() | event có đủ 14 thuộc tính clonable (locale='de', primary_color='#123456'...); 1 extra_link, 1 track, 1 tag mới; 1 room mới với availability 2026-06-10 09:00–17:00 (không dời); event.settings 'foo'=='bar'; review_phase copy start=2026-05-01, end=2026-05-10, is_active=False; event.cfp.default_type là bản copy của Talk (placeholder cũ bị xoá); template thường được copy; initialise_event(event) được gọi; signal event_copy_data gửi với other=source.slug | Đúng như kết quả mong đợi | **Pass** |
| `V2-001-BB-02` | Phân hoạch | Ngày bắt đầu sự kiện đích: P2; skip_attributes: P2; teams: P2; Phòng đích: P1; Phòng nguồn: P2; Cài đặt nguồn: P2; Mốc giai đoạn đánh giá: P1; Cờ mẫu thư tự tạo: P2 | source.date_from = 2026-06-10; event.date_from = 2026-07-10 (+30 ngày), chưa có room; source.primary_color='#123456', event.primary_color='#abcdef'; team T có limit_tracks=[track A của source]; source chỉ có 1 room không visible; source.settings chỉ có 'logo_file'='file://abc.png'; review_phase start=None, end=None; source chỉ có 1 template is_auto_created=True | skip_attributes=['primary_color'], teams=[T] | event.primary_color vẫn '#abcdef', các thuộc tính khác được copy; cfp.copy_data_from nhận skip_attributes=['primary_color']; T.limit_events chứa event, T.limit_tracks thêm A' (bản copy); không có room nào được copy từ source; event.settings không có 'logo_file'; review_phase copy start=None, end=None (không lỗi); template auto-created của source không được copy (chỉ có template do initialise_event tạo) | Đúng như kết quả mong đợi | **Pass** |
| `V2-001-BB-03` | Phân hoạch | Ngày bắt đầu sự kiện đích: P3; skip_attributes: P3; teams: P3; Phòng đích: P2; Mốc giai đoạn đánh giá: P2 | source.date_from = 2026-06-10; event.date_from = 2026-06-09 (-1 ngày); event đã có 1 room; source có 2 room visible; team T có limit_tracks=[track B của event khác]; review_phase start=2026-05-10, end=2026-05-20 | skip_attributes=['khong_ton_tai'], teams=[T] | Không lỗi; thuộc tính copy như skip_attributes=None; T.limit_events chứa event, không thêm track nào (không KeyError); event vẫn chỉ 1 room, không copy availability; review_phase copy start=2026-05-09, end=2026-05-19, is_active=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-001-BB-04` | Biên | Ngày bắt đầu sự kiện đích: 2026-06-10 (biên, lệch 0 ngày) | source.date_from = 2026-06-10; event.date_from = 2026-06-10; review_phase start=2026-05-01, end=2026-05-10, is_active=True | copy_event_data(event, source), skip_attributes=None, teams=() | review_phase copy có start=2026-05-01, end=2026-05-10, is_active=False; review_phases cũ của event bị xoá | Đúng như kết quả mong đợi | **Pass** |
| `V2-001-BB-05` | Cận biên | Ngày bắt đầu sự kiện đích: 2026-06-09 (cận dưới, lệch -1 ngày) | source.date_from = 2026-06-10; event.date_from = 2026-06-09; source có 1 room visible với availability 2026-06-10 09:00–17:00; event chưa có room | teams=() | event có 1 room mới; availability 2026-06-09 09:00–17:00 | Đúng như kết quả mong đợi | **Pass** |
| `V2-001-BB-06` | Cận biên | Ngày bắt đầu sự kiện đích: 2026-06-11 (cận trên, lệch +1 ngày) | source.date_from = 2026-06-10; event.date_from = 2026-06-11; review_phase start=2026-05-01, end=None | copy_event_data(event, source), skip_attributes=None, teams=() | review_phase copy có start=2026-05-02, end=None, is_active=False | Đúng như kết quả mong đợi | **Pass** |
