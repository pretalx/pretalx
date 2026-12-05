# Kiểm thử Hộp đen hợp nhất — V2-377 (`cfp_deadlines`)

- **File nguồn:** `src/pretalx/submission/domain/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_377_cfp_deadlines.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Submission_types_by_deadline(event) | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | mức bình thường giữa vùng hợp lệ | số mốc hạn / loại đề xuất: 0 (biên dưới), 1 (cận biên), 2 (nhiều phần tử) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Event.cfp.deadline, Event.tz.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event.cfp.deadline | P1: None (không có hạn chung CfP); P2: datetime hợp lệ (có hạn chung CfP) | — |
| Submission_types_by_deadline(event) | P1: rỗng {}; P2: có >= 1 mốc hạn với danh sách SubmissionType | — |
| Event.tz | P1: múi giờ hợp lệ (UTC / múi giờ khác UTC) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-377-BB-01` | Phân hoạch | event.cfp.deadline: P1; submission_types_by_deadline: P1; event.tz: P1 | submission_types_by_deadline(event) trả {} | cfp_deadlines(event) với cfp.deadline=None, tz=UTC | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-377-BB-02` | Phân hoạch | event.cfp.deadline: P2; submission_types_by_deadline: P1; event.tz: P1 | submission_types_by_deadline(event) trả {} | cfp_deadlines(event) với cfp.deadline=2026-06-01 12:00:00+00:00, tz=UTC+7 | [(2026-06-01 19:00:00+07:00, None)] | Đúng như kết quả mong đợi | **Pass** |
| `V2-377-BB-03` | Phân hoạch | event.cfp.deadline: P1; submission_types_by_deadline: P2; event.tz: P1 | submission_types_by_deadline(event) trả {dt1: [st1, st2]} | cfp_deadlines(event) với cfp.deadline=None, tz=UTC+7 | [(dt1_utc7, st1), (dt1_utc7, st2)] | Đúng như kết quả mong đợi | **Pass** |
| `V2-377-BB-04` | Phân hoạch | event.cfp.deadline: P2; submission_types_by_deadline: P2; event.tz: P1 | submission_types_by_deadline(event) trả {dt1: [st1]} | cfp_deadlines(event) với cfp.deadline=dt_cfp, tz=UTC+7 | [(dt1_utc7, st1), (dt_cfp_utc7, None)] | Đúng như kết quả mong đợi | **Pass** |
| `V2-377-BB-05` | Biên | len(submission_types_by_deadline(event)) = 0 (biên dưới) | cfp.deadline=None, tz=UTC | submission_types_by_deadline trả {} | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-377-BB-06` | Cận biên | len(submission_types_by_deadline(event)) = 1, len(types) = 1 (min + 1) | cfp.deadline=None, tz=UTC | submission_types_by_deadline trả {dt1: [st1]} | [(dt1, st1)] | Đúng như kết quả mong đợi | **Pass** |
| `V2-377-BB-07` | Cận biên | len(submission_types_by_deadline(event)) = 2, mỗi mốc có 1 loại (min + 2) | cfp.deadline=None, tz=UTC | submission_types_by_deadline trả {dt1: [st1], dt2: [st2]} | [(dt1, st1), (dt2, st2)] | Đúng như kết quả mong đợi | **Pass** |
