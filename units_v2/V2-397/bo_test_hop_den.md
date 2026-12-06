# Kiểm thử Hộp đen hợp nhất — V2-397 (`is_speaker`)

- **File nguồn:** `src/pretalx/submission/rules.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_397_is_speaker.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số diễn giả (obj.speakers.all()) | Số lượng phần tử (bước nhảy 1) | 2 diễn giả | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Người dùng (`user`), Đối tượng bài nộp (`obj`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Người dùng (user) | P1: ẩn danh (is_anonymous=True); P2: đã đăng nhập (is_anonymous=False) có pk khớp diễn giả; P3: đã đăng nhập (is_anonymous=False) có pk không khớp diễn giả nào | — |
| Đối tượng bài nộp (obj) | P1: None (hoặc obj.submission=None); P2: chưa lưu (_state.adding=True); P3: bài nộp đã lưu (_state.adding=False); P4: đối tượng bọc có .submission đã lưu | — |
| Số diễn giả (obj.speakers.all()) | P1: rỗng (0 diễn giả); P2: có ít nhất 1 diễn giả (>= 1) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-397-BB-01` | Phân hoạch | obj: P1; user: P2 | — | user(pk=1, is_anonymous=False), obj=None | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-02` | Phân hoạch | obj: P2; user: P2 | obj._state.adding=True | user(pk=1, is_anonymous=False), obj chưa lưu | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-03` | Phân hoạch | obj: P3; user: P1 | obj._state.adding=False, speakers=[user_id=1] | user(pk=1, is_anonymous=True), obj | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-04` | Phân hoạch | obj: P3; user: P2 | obj._state.adding=False, speakers=[user_id=1, user_id=2] | user(pk=1, is_anonymous=False), obj | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-05` | Phân hoạch | obj: P3; user: P3 | obj._state.adding=False, speakers=[user_id=2] | user(pk=1, is_anonymous=False), obj | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-06` | Phân hoạch | obj: P4; user: P2 | wrapper.submission đã lưu, speakers=[user_id=7] | user(pk=7, is_anonymous=False), wrapper | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-07` | Biên | len(obj.speakers.all()) = 0 (biên dưới vòng lặp) | user(pk=1, is_anonymous=False), obj._state.adding=False | speakers=[] | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-08` | Cận biên | len(obj.speakers.all()) = 1 (min + 1, khớp) | user(pk=1, is_anonymous=False), obj._state.adding=False | speakers=[user_id=1] | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-09` | Cận biên | len(obj.speakers.all()) = 2 (min + 2, khớp ở phần tử thứ 2) | user(pk=2, is_anonymous=False), obj._state.adding=False | speakers=[user_id=1, user_id=2] | True | Đúng như kết quả mong đợi | **Pass** |
