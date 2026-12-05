# Bộ kiểm thử Hộp đen hợp nhất — V2-090 (`shred_speaker_profile`)

- **File nguồn:** `src/pretalx/person/domain/profile.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_090_shred_speaker_profile.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `profile.answers` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử `answers`: 0 (Biên), 1 (Cận biên), 2 (Cận biên).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `profile.is_managed`, `profile.submissions.exists()`, `profile.profile_picture`, `user`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `profile.is_managed` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True (hồ sơ managed → cho phép xóa) | P2: False → ValueError | Không có biên số – chỉ phân hoạch |
| `profile.submissions.exists()` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: False (không có bài nộp → cho phép xóa) | P2: True (có bài nộp) → ValueError | Không có biên số – chỉ phân hoạch |
| `profile.answers` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng (0 phần tử); P2: không rỗng (≥1 phần tử) | — | số phần tử `answers`: 0 (Biên), 1 (Cận biên), 2 (Cận biên) |
| `profile.profile_picture` | date (YYYY-MM-DD) | Norm (mặc định hợp lệ) | P1: None (không có ảnh); P2: có đối tượng ảnh (gọi save(update_fields=["updated"])) | — | Không có biên số – chỉ phân hoạch |
| `user` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None (mặc định); P2: đối tượng User | — | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-090-BB-01` | Phân hoạch | is_managed: P2 (False) | profile.is_managed=False | shred_speaker_profile(profile) | ValueError("Only managed speaker profiles can be deleted this way."), không xóa gì | Đúng như kết quả mong đợi | **Pass** |
| `V2-090-BB-02` | Phân hoạch | is_managed: P1; submissions.exists(): P2 (True) | profile.is_managed=True, submissions.exists()=True | shred_speaker_profile(profile) | ValueError("Speaker profiles with submissions cannot be deleted."), không xóa gì | Đúng như kết quả mong đợi | **Pass** |
| `V2-090-BB-03` | Phân hoạch | is_managed: P1; submissions: P1; answers: P1 (rỗng); profile_picture: P1 (None); user: P1 (None) | Hồ sơ managed, không bài nộp, 0 answer, không ảnh | shred_speaker_profile(profile) | Xóa mails, feedback, logged_actions, profile; không gọi picture.save; ghi log với person=None và data đúng | Đúng như kết quả mong đợi | **Pass** |
| `V2-090-BB-04` | Phân hoạch | is_managed: P1; submissions: P1; answers: P2 (2 phần tử); profile_picture: P2 (có ảnh); user: P2 | Hồ sơ managed, 2 answer, có profile_picture, user=actor | shred_speaker_profile(profile, user=actor) | Gọi delete() trên cả 2 answer, gọi picture.save(update_fields=["updated"]), xóa profile và ghi log với person=actor | Đúng như kết quả mong đợi | **Pass** |
| `V2-090-BB-05` | Biên | len(profile.answers) == 0 (vòng lặp 0 lần) | is_managed=True, submissions.exists()=False, answers=[] | shred_speaker_profile(profile) | Vòng lặp không chạy lần nào, xóa profile và ghi log thành công | Đúng như kết quả mong đợi | **Pass** |
| `V2-090-BB-06` | Cận biên | len(profile.answers) == 1 (0 + 1, vòng lặp 1 lần) | is_managed=True, submissions.exists()=False, answers=[ans1] | shred_speaker_profile(profile) | Gọi ans1.delete() đúng 1 lần, xóa profile và ghi log thành công | Đúng như kết quả mong đợi | **Pass** |
| `V2-090-BB-07` | Cận biên | len(profile.answers) == 2 (1 + 1, vòng lặp 2 lần) | is_managed=True, submissions.exists()=False, answers=[ans1, ans2] | shred_speaker_profile(profile) | Gọi delete() đúng 1 lần trên mỗi phần tử ans1, ans2, xóa profile và ghi log thành công | Đúng như kết quả mong đợi | **Pass** |
