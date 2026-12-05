# Kiểm thử Hộp đen hợp nhất — V2-316 (`SpeakerTable.get_visible_submissions`)

- **File nguồn:** `src/pretalx/orga/tables/speaker.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_316_SpeakerTable_get_visible_submissions.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Self.paginated_rows | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | độ dài `len(self.paginated_rows)`: 0, 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Record.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Record | P1: đã có thuộc tính visible_submissions → trả về trực tiếp không prefetch; P2: chưa có thuộc tính visible_submissions và thuộc self.paginated_rows → gọi prefetch_related_objects rồi trả về | P3: chưa có visible_submissions và không nằm trong self.paginated_rows → AttributeError |
| Self.paginated_rows | P1: danh sách có ≥ 1 dòng chứa record | P2: danh sách rỗng [] khi record chưa có visible_submissions → AttributeError |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-316-BB-01` | Phân hoạch | record: P1 | record.visible_submissions = [sub1]; self.paginated_rows = [] | SpeakerTable.get_visible_submissions(self_gia, record) | Trả về [sub1], không gọi prefetch_related_objects | Đúng như kết quả mong đợi | **Pass** |
| `V2-316-BB-02` | Phân hoạch | record: P2; self.paginated_rows: P1 | record chưa có visible_submissions; self.paginated_rows = [row(record)]; stub prefetch_related_objects gán visible_submissions = [sub1, sub2] | SpeakerTable.get_visible_submissions(self_gia, record) | Gọi prefetch_related_objects đúng tham số submissions_for_user(event, user).order_by('title') và trả về [sub1, sub2] | Đúng như kết quả mong đợi | **Pass** |
| `V2-316-BB-03` | Phân hoạch | record: P3; self.paginated_rows: P2 | record chưa có visible_submissions; self.paginated_rows = [] | SpeakerTable.get_visible_submissions(self_gia, record) | Gọi prefetch_related_objects với [] và phát sinh AttributeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-316-BB-04` | Cận biên | len(self.paginated_rows) = 0 (min-1 cho tập chứa record) | record chưa có visible_submissions; self.paginated_rows = [] | SpeakerTable.get_visible_submissions(self_gia, record) | Gọi prefetch_related_objects với [] và phát sinh AttributeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-316-BB-05` | Biên | len(self.paginated_rows) = 1 (min chứa record) | record chưa có visible_submissions; self.paginated_rows = [row(record)] | SpeakerTable.get_visible_submissions(self_gia, record) | Prefetch danh sách 1 phần tử [record] và trả về record.visible_submissions | Đúng như kết quả mong đợi | **Pass** |
| `V2-316-BB-06` | Cận biên | len(self.paginated_rows) = 2 (min+1) | record chưa có visible_submissions; self.paginated_rows = [row(record), row(other)] | SpeakerTable.get_visible_submissions(self_gia, record) | Prefetch danh sách 2 phần tử [record, other] và trả về record.visible_submissions | Đúng như kết quả mong đợi | **Pass** |
