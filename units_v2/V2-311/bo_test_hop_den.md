# Kiểm thử Hộp đen hợp nhất — V2-311 (`can_view_speaker_names`)

- **File nguồn:** `src/pretalx/orga/rules.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_311_can_view_speaker_names.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Đội reviewer của user trong event | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số team: 0, 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Event.active_review_phase.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Đội reviewer của user trong event | P1: không có team; P2: tất cả team force_hide_speaker_names=True; P3: có ít nhất 1 team không force_hide | — |
| Event.active_review_phase | P1: None; P2: phase.can_see_speaker_names=True; P3: =False | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U213-BB-01` | Phân hoạch | đội reviewer của user trong event: P1; event.active_review_phase: P3 | user không thuộc team reviewer; phase active can_see_speaker_names=False | can_view_speaker_names(user, submission) | False | Đúng như kết quả mong đợi | **Pass** |
| `U213-BB-02` | Phân hoạch | đội reviewer của user trong event: P2; event.active_review_phase: P2 | user ở 1 team reviewer force_hide_speaker_names=True; phase active can_see_speaker_names=True | can_view_speaker_names(user, submission) | False (mọi team đều force_hide, bỏ qua phase) | Đúng như kết quả mong đợi | **Pass** |
| `U213-BB-03` | Phân hoạch | đội reviewer của user trong event: P3; event.active_review_phase: P1 | user ở 1 team reviewer force_hide=False; không có review phase active | can_view_speaker_names(user, submission) | False | Đúng như kết quả mong đợi | **Pass** |
| `U213-BB-04` | Biên | số team: 0 | user không thuộc team reviewer; phase cho phép (can_see_speaker_names=True) | can_view_speaker_names(user, submission) | True | Đúng như kết quả mong đợi | **Pass** |
| `U213-BB-05` | Cận biên | số team: 1 không force_hide | user ở 1 team force_hide=False; phase cho phép | can_view_speaker_names(user, submission) | True | Đúng như kết quả mong đợi | **Pass** |
| `U213-BB-06` | Cận biên | số team: 2, 1 không force_hide | team A force_hide=True, team B False; phase cho phép | can_view_speaker_names(user, submission) | True | Đúng như kết quả mong đợi | **Pass** |
