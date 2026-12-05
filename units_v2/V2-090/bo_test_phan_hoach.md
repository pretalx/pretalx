# V2-090 · `shred_speaker_profile` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/domain/profile.py` (dòng 124–146)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_090_shred_speaker_profile.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``profile.answers``, ``profile.is_managed``, ``profile.submissions.exists()``, ``profile.profile_picture``, ``user``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``profile.answers``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `profile.is_managed` | P1: `True` (hồ sơ managed → cho phép xóa) | P2: `False` → `ValueError` | không có biên số – bool |
| `profile.submissions.exists()` | P1: `False` (không có bài nộp → cho phép xóa) | P2: `True` (có bài nộp) → `ValueError` | không có biên số – bool |
| `profile.answers` | P1: rỗng (0 phần tử); P2: không rỗng (≥1 phần tử) | — | số phần tử `answers`: 0 (Biên), 1 (Cận biên), 2 (Cận biên) |
| `profile.profile_picture` | P1: `None` (không có ảnh); P2: có đối tượng ảnh (gọi `save(update_fields=["updated"])`) | — | không có biên số – tồn tại/rỗng |
| `user` | P1: `None` (mặc định); P2: đối tượng `User` | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-090-BB-01 | `is_managed`: P2 (`False`) | `profile.is_managed=False` | `shred_speaker_profile(profile)` | `ValueError("Only managed speaker profiles can be deleted this way.")`, không xóa gì | Đúng như kết quả mong đợi | Pass |
| V2-090-BB-02 | `is_managed`: P1; `submissions.exists()`: P2 (`True`) | `profile.is_managed=True`, `submissions.exists()=True` | `shred_speaker_profile(profile)` | `ValueError("Speaker profiles with submissions cannot be deleted.")`, không xóa gì | Đúng như kết quả mong đợi | Pass |
| V2-090-BB-03 | `is_managed`: P1; `submissions`: P1; `answers`: P1 (rỗng); `profile_picture`: P1 (`None`); `user`: P1 (`None`) | Hồ sơ managed, không bài nộp, 0 answer, không ảnh | `shred_speaker_profile(profile)` | Xóa mails, feedback, logged_actions, profile; không gọi `picture.save`; ghi log với `person=None` và `data` đúng | Đúng như kết quả mong đợi | Pass |
| V2-090-BB-04 | `is_managed`: P1; `submissions`: P1; `answers`: P2 (2 phần tử); `profile_picture`: P2 (có ảnh); `user`: P2 | Hồ sơ managed, 2 answer, có `profile_picture`, `user=actor` | `shred_speaker_profile(profile, user=actor)` | Gọi `delete()` trên cả 2 answer, gọi `picture.save(update_fields=["updated"])`, xóa profile và ghi log với `person=actor` | Đúng như kết quả mong đợi | Pass |
