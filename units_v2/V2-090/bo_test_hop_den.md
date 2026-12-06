# Kiểm thử Hộp đen hợp nhất — V2-090 (`shred_speaker_profile`)

- **File nguồn:** `src/pretalx/person/domain/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_090_shred_speaker_profile.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số câu trả lời của hồ sơ (`profile.answers`) | Số lượng phần tử (bước nhảy 1) | 3 câu trả lời | 0 (không thể < 0), 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trạng thái quản lý (`profile.is_managed`), Tồn tại bài nộp (`profile.submissions.exists()`), Ảnh đại diện (`profile.profile_picture`), Người thực hiện xóa (`user`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Trạng thái quản lý (`profile.is_managed`) | P1: `True` (hồ sơ được quản lý → cho phép xóa) | P2: `False` → `ValueError` |
| Tồn tại bài nộp (`profile.submissions.exists()`) | P1: `False` (không có bài nộp → cho phép xóa) | P2: `True` (có bài nộp) → `ValueError` |
| Danh sách câu trả lời (`profile.answers`) | P1: rỗng (0 phần tử); P2: không rỗng (từ 1 phần tử trở lên) | — |
| Ảnh đại diện (`profile.profile_picture`) | P1: `None` (không có ảnh); P2: có đối tượng ảnh (gọi `save(update_fields=["updated"])`) | — |
| Người thực hiện xóa (`user`) | P1: `None` (mặc định); P2: đối tượng `User` | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-090-BB-01` | Phân hoạch | is_managed: P2 (False) | profile.is_managed=False | shred_speaker_profile(profile) | ValueError("Only managed speaker profiles can be deleted this way."), không xóa gì | Đúng như kết quả mong đợi | **Pass** |
| `V2-090-BB-02` | Phân hoạch | is_managed: P1; submissions.exists(): P2 (True) | profile.is_managed=True, submissions.exists()=True | shred_speaker_profile(profile) | ValueError("Speaker profiles with submissions cannot be deleted."), không xóa gì | Đúng như kết quả mong đợi | **Pass** |
| `V2-090-BB-03` | Phân hoạch | is_managed: P1; submissions: P1; answers: P1 (rỗng); profile_picture: P1 (None); user: P1 (None) | Hồ sơ managed, không bài nộp, 0 answer, không ảnh | shred_speaker_profile(profile) | Xóa mails, feedback, logged_actions, profile; không gọi picture.save; ghi log với person=None và data đúng | Đúng như kết quả mong đợi | **Pass** |
| `V2-090-BB-04` | Phân hoạch | is_managed: P1; submissions: P1; answers: P2 (2 phần tử); profile_picture: P2 (có ảnh); user: P2 | Hồ sơ managed, 2 answer, có profile_picture, user=actor | shred_speaker_profile(profile, user=actor) | Gọi delete() trên cả 2 answer, gọi picture.save(update_fields=["updated"]), xóa profile và ghi log với person=actor | Đúng như kết quả mong đợi | **Pass** |
| `V2-090-BB-05` | Biên | len(profile.answers) == 0 (vòng lặp 0 lần) | is_managed=True, submissions.exists()=False, answers=[] | shred_speaker_profile(profile) | Vòng lặp không chạy lần nào, xóa profile và ghi log thành công | Đúng như kết quả mong đợi | **Pass** |
| `V2-090-BB-06` | Cận biên | len(profile.answers) == 1 (0 + 1, vòng lặp 1 lần) | is_managed=True, submissions.exists()=False, answers=[ans1] | shred_speaker_profile(profile) | Gọi ans1.delete() đúng 1 lần, xóa profile và ghi log thành công | Đúng như kết quả mong đợi | **Pass** |
| `V2-090-BB-07` | Cận biên | len(profile.answers) == 2 (1 + 1, vòng lặp 2 lần) | is_managed=True, submissions.exists()=False, answers=[ans1, ans2] | shred_speaker_profile(profile) | Gọi delete() đúng 1 lần trên mỗi phần tử ans1, ans2, xóa profile và ghi log thành công | Đúng như kết quả mong đợi | **Pass** |
