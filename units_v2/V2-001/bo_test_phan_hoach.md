# U002 · `copy_event_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/domain/event.py` (dòng 154–336)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U002_copy_event_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `event.date_from & source.date_from (chênh lệch ngày)`, `teams`, `review_phase.start/end`, `skip_attributes`, `event.rooms`, `source.rooms`, `source.settings (hierarkey)`, `source.cfp.default_type`, `source.mail_templates.is_auto_created`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`event.date_from & source.date_from (chênh lệch ngày)`, `teams`, `review_phase.start/end`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event.date_from & source.date_from (chênh lệch ngày) | P1: delta = 0; P2: delta > 0; P3: delta < 0 | - | delta: -1 ngày, 0, +1 ngày, nom +30 ngày |
| skip_attributes | P1: None/[] (copy đủ 14 thuộc tính); P2: list chứa tên thuộc tính hợp lệ; P3: list chứa tên không thuộc danh sách (bị bỏ qua) | - | không có biên số – chỉ phân hoạch |
| teams | P1: () rỗng; P2: team có limit_tracks thuộc source; P3: team có limit_tracks không thuộc source | - | số team: 0, 1, 2 |
| event.rooms | P1: event chưa có room → copy room visible + availability dời delta; P2: event đã có room → không copy | - | không có biên số – chỉ phân hoạch |
| source.rooms | P1: room visible; P2: room không visible (không copy) | - | không có biên số – chỉ phân hoạch |
| source.settings (hierarkey) | P1: value thường; P2: value bắt đầu 'file://' (bỏ qua) | - | không có biên số – chỉ phân hoạch |
| review_phase.start/end | P1: None; P2: có giá trị (dời delta) | - | start: None, có giá trị |
| source.cfp.default_type | P1: là 1 trong source.submission_types → thay default của event | - | không có biên số – chỉ phân hoạch |
| source.mail_templates.is_auto_created | P1: False (copy); P2: True (không copy) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U002-BB-01 | delta = event.date_from - source.date_from: P1; skip_attributes: P1; teams: P1; event.rooms: P1; source.rooms: P1; source.settings (hierarkey): P1; review_phase.start/end: P2; source.cfp.default_type: P1; source.mail_templates.is_auto_created: P1 | event mới cùng date_from với source, chưa có room; source có locale='de', primary_color='#123456', 1 extra_link, 1 track, 1 tag, 1 room visible có availability 2026-06-10 09:00–17:00, setting 'foo'='bar', review_phase start=2026-05-01 end=2026-05-10 is_active=True, 2 submission_type (Talk=default, Workshop), 1 mail template is_auto_created=False | skip_attributes=None, teams=() | event có đủ 14 thuộc tính clonable (locale='de', primary_color='#123456'...); 1 extra_link, 1 track, 1 tag mới; 1 room mới với availability 2026-06-10 09:00–17:00 (không dời); event.settings 'foo'=='bar'; review_phase copy start=2026-05-01, end=2026-05-10, is_active=False; event.cfp.default_type là bản copy của Talk (placeholder cũ bị xoá); template thường được copy; initialise_event(event) được gọi; signal event_copy_data gửi với other=source.slug | Đúng như kết quả mong đợi | Pass |
| U002-BB-02 | delta = event.date_from - source.date_from: P2; skip_attributes: P2; teams: P2; event.rooms: P1; source.rooms: P2; source.settings (hierarkey): P2; review_phase.start/end: P1; source.mail_templates.is_auto_created: P2 | event.date_from = source.date_from + 30 ngày, chưa có room; source.primary_color='#123456', event.primary_color='#abcdef'; team T có limit_tracks=[track A của source]; source chỉ có 1 room không visible; source.settings chỉ có 'logo_file'='file://abc.png'; review_phase start=None, end=None; source chỉ có 1 template is_auto_created=True | skip_attributes=['primary_color'], teams=[T] | event.primary_color vẫn '#abcdef', các thuộc tính khác được copy; cfp.copy_data_from nhận skip_attributes=['primary_color']; T.limit_events chứa event, T.limit_tracks thêm A' (bản copy); không có room nào được copy từ source; event.settings không có 'logo_file'; review_phase copy start=None, end=None (không lỗi); template auto-created của source không được copy (chỉ có template do initialise_event tạo) | Đúng như kết quả mong đợi | Pass |
| U002-BB-03 | delta = event.date_from - source.date_from: P3; skip_attributes: P3; teams: P3; event.rooms: P2; review_phase.start/end: P2 | event.date_from = source.date_from - 1 ngày; event đã có 1 room; source có 2 room visible; team T có limit_tracks=[track B của event khác]; review_phase start=2026-05-10, end=2026-05-20 | skip_attributes=['khong_ton_tai'], teams=[T] | Không lỗi; thuộc tính copy như skip_attributes=None; T.limit_events chứa event, không thêm track nào (không KeyError); event vẫn chỉ 1 room, không copy availability; review_phase copy start=2026-05-09, end=2026-05-19, is_active=False | Đúng như kết quả mong đợi | Pass |
