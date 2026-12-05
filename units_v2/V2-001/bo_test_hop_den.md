# Kiểm thử Hộp đen hợp nhất — V2-001 (`copy_event_data`)

- **File nguồn:** `src/pretalx/event/domain/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_001_copy_event_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Event.date_from & source.date_from (chênh lệch ngày) | date (YYYY-MM-DD) (ε = 1 ngày) | mức bình thường giữa vùng hợp lệ | delta: -1 ngày, 0, +1 ngày, nom +30 ngày |
| Teams | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số team: 0, 1, 2 |
| Review_phase.start/end | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | mức bình thường giữa vùng hợp lệ | start: None, có giá trị |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Skip_attributes, Event.rooms, Source.rooms, Source.settings (cấu hình), Source.cfp.default_type, Source.mail_templates.is_auto_created.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event.date_from & source.date_from (chênh lệch ngày) | P1: delta = 0; P2: delta > 0; P3: delta < 0 | — |
| Skip_attributes | P1: None/[] (copy đủ 14 thuộc tính); P2: list chứa tên thuộc tính hợp lệ; P3: list chứa tên không thuộc danh sách (bị bỏ qua) | — |
| Teams | P1: () rỗng; P2: team có limit_tracks thuộc source; P3: team có limit_tracks không thuộc source | — |
| Event.rooms | P1: event chưa có room → copy room visible + availability dời delta; P2: event đã có room → không copy | — |
| Source.rooms | P1: room visible; P2: room không visible (không copy) | — |
| Source.settings (cấu hình) | P1: value thường; P2: value bắt đầu 'file://' (bỏ qua) | — |
| Review_phase.start/end | P1: None; P2: có giá trị (dời delta) | — |
| Source.cfp.default_type | P1: là 1 trong source.submission_types → thay default của event | — |
| Source.mail_templates.is_auto_created | P1: False (copy); P2: True (không copy) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U002-BB-01` | Phân hoạch | delta = event.date_from - source.date_from: P1; skip_attributes: P1; teams: P1; event.rooms: P1; source.rooms: P1; source.settings (hierarkey): P1; review_phase.start/end: P2; source.cfp.default_type: P1; source.mail_templates.is_auto_created: P1 | event mới cùng date_from với source, chưa có room; source có locale='de', primary_color='#123456', 1 extra_link, 1 track, 1 tag, 1 room visible có availability 2026-06-10 09:00–17:00, setting 'foo'='bar', review_phase start=2026-05-01 end=2026-05-10 is_active=True, 2 submission_type (Talk=default, Workshop), 1 mail template is_auto_created=False | skip_attributes=None, teams=() | event có đủ 14 thuộc tính clonable (locale='de', primary_color='#123456'...); 1 extra_link, 1 track, 1 tag mới; 1 room mới với availability 2026-06-10 09:00–17:00 (không dời); event.settings 'foo'=='bar'; review_phase copy start=2026-05-01, end=2026-05-10, is_active=False; event.cfp.default_type là bản copy của Talk (placeholder cũ bị xoá); template thường được copy; initialise_event(event) được gọi; signal event_copy_data gửi với other=source.slug | Đúng như kết quả mong đợi | **Pass** |
| `U002-BB-02` | Phân hoạch | delta = event.date_from - source.date_from: P2; skip_attributes: P2; teams: P2; event.rooms: P1; source.rooms: P2; source.settings (hierarkey): P2; review_phase.start/end: P1; source.mail_templates.is_auto_created: P2 | event.date_from = source.date_from + 30 ngày, chưa có room; source.primary_color='#123456', event.primary_color='#abcdef'; team T có limit_tracks=[track A của source]; source chỉ có 1 room không visible; source.settings chỉ có 'logo_file'='file://abc.png'; review_phase start=None, end=None; source chỉ có 1 template is_auto_created=True | skip_attributes=['primary_color'], teams=[T] | event.primary_color vẫn '#abcdef', các thuộc tính khác được copy; cfp.copy_data_from nhận skip_attributes=['primary_color']; T.limit_events chứa event, T.limit_tracks thêm A' (bản copy); không có room nào được copy từ source; event.settings không có 'logo_file'; review_phase copy start=None, end=None (không lỗi); template auto-created của source không được copy (chỉ có template do initialise_event tạo) | Đúng như kết quả mong đợi | **Pass** |
| `U002-BB-03` | Phân hoạch | delta = event.date_from - source.date_from: P3; skip_attributes: P3; teams: P3; event.rooms: P2; review_phase.start/end: P2 | event.date_from = source.date_from - 1 ngày; event đã có 1 room; source có 2 room visible; team T có limit_tracks=[track B của event khác]; review_phase start=2026-05-10, end=2026-05-20 | skip_attributes=['khong_ton_tai'], teams=[T] | Không lỗi; thuộc tính copy như skip_attributes=None; T.limit_events chứa event, không thêm track nào (không KeyError); event vẫn chỉ 1 room, không copy availability; review_phase copy start=2026-05-09, end=2026-05-19, is_active=False | Đúng như kết quả mong đợi | **Pass** |
| `U002-BB-04` | Biên | delta: 0 | event.date_from = source.date_from; review_phase start=2026-05-01, end=2026-05-10, is_active=True | copy_event_data(event, source), skip_attributes=None, teams=() | review_phase copy có start=2026-05-01, end=2026-05-10, is_active=False; review_phases cũ của event bị xoá | Đúng như kết quả mong đợi | **Pass** |
| `U002-BB-05` | Cận biên | delta: -1 ngày | event.date_from = source.date_from - 1 ngày; source có 1 room visible với availability 2026-06-10 09:00–17:00; event chưa có room | teams=() | event có 1 room mới; availability 2026-06-09 09:00–17:00 | Đúng như kết quả mong đợi | **Pass** |
| `U002-BB-06` | Cận biên | delta: +1 ngày | event.date_from = source.date_from + 1 ngày; review_phase start=2026-05-01, end=None | copy_event_data(event, source), skip_attributes=None, teams=() | review_phase copy có start=2026-05-02, end=None, is_active=False | Đúng như kết quả mong đợi | **Pass** |
