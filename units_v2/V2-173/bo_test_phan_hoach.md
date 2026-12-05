# V2-173 · `AddSpeakerForm.add_speaker_to` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 270–281)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_173_AddSpeakerForm_add_speaker_to.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.has_speaker_data``, ``speaker.user_id` (từ `self._resolve_speaker(user)`)`, ``self.cleaned_data.get("locale")``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.has_speaker_data` | P1: `False` → trả về `None`; P2: `True` → giải quyết và thêm diễn giả | không có | không có biên số – chỉ phân hoạch |
| `speaker.user_id` (từ `self._resolve_speaker(user)`) | P1: có `user_id` (truthy) → gọi `notify_speaker_added`; P2: `user_id` là `None` → gọi `self._send_invite_if_requested` | không có | không có biên số – chỉ phân hoạch |
| `self.cleaned_data.get("locale")` | P1: chuỗi không rỗng (vd. `"de"`) → truyền `locale="de"`; P2: rỗng (`""`) hoặc không có → truyền `locale=None` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-173-BB-01 | `has_speaker_data`: P1 | `self.has_speaker_data = False` | `add_speaker_to(submission, user=u)` | Trả về `None`, không gọi `add_speaker` | Đúng như kết quả mong đợi | Pass |
| V2-173-BB-02 | `has_speaker_data`: P2; `speaker.user_id`: P1; `locale`: P1 | `speaker = Speaker(user_id=10)`, `cleaned_data={"locale": "de"}` | `add_speaker_to(submission, user=u)` | Gọi `add_speaker(submission, speaker, log_user=u)` và `notify_speaker_added(submission, speaker, locale="de")`, không gọi `_send_invite_if_requested`, trả về `speaker` | Đúng như kết quả mong đợi | Pass |
| V2-173-BB-03 | `has_speaker_data`: P2; `speaker.user_id`: P1; `locale`: P2 | `speaker = Speaker(user_id=11)`, `cleaned_data={"locale": ""}` | `add_speaker_to(submission)` | Gọi `add_speaker(submission, speaker, log_user=None)` và `notify_speaker_added(submission, speaker, locale=None)`, trả về `speaker` | Đúng như kết quả mong đợi | Pass |
| V2-173-BB-04 | `has_speaker_data`: P2; `speaker.user_id`: P2 | `speaker = Speaker(user_id=None)` | `add_speaker_to(submission, user=u)` | Gọi `add_speaker(submission, speaker, log_user=u)` và `_send_invite_if_requested(speaker, submission=submission, user=u)`, không gọi `notify_speaker_added`, trả về `speaker` | Đúng như kết quả mong đợi | Pass |
