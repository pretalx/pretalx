# Kiểm thử Hộp đen hợp nhất — V2-097 (`AccessCodeSendForm.__init__`)

- **File nguồn:** `src/pretalx/submission/interfaces/forms/access_code.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_097_AccessCodeSendForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách chủ đề (`instance.tracks.all()`) | Số lượng phần tử (bước nhảy 1) | 3 chủ đề | `0` (biên rỗng, không thể < 0), `1` (cận biên `0+1`), `2` (cận biên `0+2`) |
| Danh sách loại bài nộp (`instance.submission_types.all()`) | Số lượng phần tử (bước nhảy 1) | 3 loại bài | `0` (biên rỗng, không thể < 0), `1` (cận biên `0+1`), `2` (cận biên `0+2`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Thời hạn hiệu lực (`instance.valid_until`), Giá trị khởi tạo bổ sung (`kwargs["initial"]`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách chủ đề (`instance.tracks.all()`) | P1: rỗng ([]); P2: không rỗng (≥1 chủ đề) | — |
| Danh sách loại bài nộp (`instance.submission_types.all()`) | P1: rỗng ([]); P2: không rỗng (≥1 loại bài) | — |
| Thời hạn hiệu lực (`instance.valid_until`) | P1: None (không ghi hạn); P2: đối tượng datetime (ghi hạn YYYY-MM-DD HH:MM) | — |
| Giá trị khởi tạo bổ sung (`kwargs["initial"]`) | P1: không truyền ({}); P2: truyền sẵn dict có khóa khác (giữ nguyên khóa cũ + thêm subject, text) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-097-BB-01` | Phân hoạch | tracks: P1; submission_types: P1; valid_until: P1 (None); initial: P1 | Stub get_mail_context, truncate_subject, format_map, forms.Form.__init__ | tracks=[], submission_types=[], valid_until=None | initial["text"] chứa câu chung "submit a proposal to our CfP.", không chứa câu track/type/valid_until | Đúng như kết quả mong đợi | **Pass** |
| `V2-097-BB-02` | Phân hoạch | tracks: P2; submission_types: P1; valid_until: P1 | Stub phụ thuộc | tracks=[Track("Security")], submission_types=[], valid_until=None | initial["text"] chứa "track(s): Security.", không chứa câu chung và không chứa câu session type | Đúng như kết quả mong đợi | **Pass** |
| `V2-097-BB-03` | Phân hoạch | tracks: P1; submission_types: P2; valid_until: P2 | Stub phụ thuộc | tracks=[], submission_types=[Type("Talk")], valid_until=2026-06-15 14:30:00 | initial["text"] chứa "session type(s): Talk." và "valid until 2026-06-15 14:30.", không chứa câu chung | Đúng như kết quả mong đợi | **Pass** |
| `V2-097-BB-04` | Phân hoạch | tracks: P2; submission_types: P2; valid_until: P2; initial: P2 | initial={"to": "user@example.com"} | tracks=[T1, T2], submission_types=[S1, S2], valid_until=2026-12-31 23:59:00, initial={"to": "user@example.com"} | initial giữ nguyên "to", chứa cả danh sách tracks ("T1, T2"), session types ("S1, S2"), "valid until 2026-12-31 23:59.", không chứa câu chung | Đúng như kết quả mong đợi | **Pass** |
| `V2-097-BB-05` | Biên | len(tracks) == 0, len(submission_types) == 0 | valid_until=None | tracks=[], submission_types=[] | Không liệt kê track hay session type; có câu chung "submit a proposal to our CfP." | Đúng như kết quả mong đợi | **Pass** |
| `V2-097-BB-06` | Cận biên | len(tracks) == 1 (0 + 1) | submission_types=[], valid_until=None | tracks=[Track("A")] | Chứa "track(s): A." (không có dấu phẩy) | Đúng như kết quả mong đợi | **Pass** |
| `V2-097-BB-07` | Cận biên | len(tracks) == 2 (1 + 1) | submission_types=[], valid_until=None | tracks=[Track("A"), Track("B")] | Chứa "track(s): A, B." (nối bằng ", ") | Đúng như kết quả mong đợi | **Pass** |
| `V2-097-BB-08` | Cận biên | len(submission_types) == 1 (0 + 1) | tracks=[], valid_until=None | submission_types=[Type("Talk")] | Chứa "session type(s): Talk." (không có dấu phẩy) | Đúng như kết quả mong đợi | **Pass** |
| `V2-097-BB-09` | Cận biên | len(submission_types) == 2 (1 + 1) | tracks=[], valid_until=None | submission_types=[Type("Talk"), Type("Workshop")] | Chứa "session type(s): Talk, Workshop." (nối bằng ", ") | Đúng như kết quả mong đợi | **Pass** |
