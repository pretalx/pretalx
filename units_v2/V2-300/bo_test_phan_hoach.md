# V2-300 · `Recipient.get_display_name` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/recipient.py` (dòng 45–49)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_300_Recipient_get_display_name.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self._speaker``, ``event``, ``allow_empty``, ``self.user.get_speaker(event, create=False)``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self._speaker` | P1: đối tượng speaker khác `None` → ưu tiên dùng `_speaker`; P2: `None` → tra cứu theo `event` hoặc fallback `self.user` | không có | không có biên số – chỉ phân hoạch |
| `event` | P1: `None` (mặc định) → không tra cứu speaker theo event; P2: đối tượng `Event` khác `None` → gọi `self.user.get_speaker(event, create=False)` khi `_speaker is None` | không có | không có biên số – chỉ phân hoạch |
| `allow_empty` | P1: `False` (mặc định); P2: `True` (truyền nguyên vẹn vào `get_display_name`) | không có | không có biên (`bool`) |
| `self.user.get_speaker(event, create=False)` | P1: trả về speaker khác `None`; P2: trả về `None` → fallback `self.user` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-300-BB-01 | `self._speaker`: P1; `event`: P1; `allow_empty`: P1 | `self._speaker` có tên `"Speaker A"`, `self.user` có tên `"User A"` | `get_display_name(event=None, allow_empty=False)` | Trả về `"Speaker A"`, không gọi `self.user.get_speaker` | Đúng như kết quả mong đợi | Pass |
| V2-300-BB-02 | `self._speaker`: P1; `event`: P2; `allow_empty`: P2 | `self._speaker` có sẵn, `event` khác `None` | `get_display_name(event=event, allow_empty=True)` | Trả về tên từ `self._speaker.get_display_name(allow_empty=True)`, không gọi `self.user.get_speaker` | Đúng như kết quả mong đợi | Pass |
| V2-300-BB-03 | `self._speaker`: P2; `event`: P2; `get_speaker`: P1; `allow_empty`: P1 | `self._speaker=None`, `user.get_speaker(event, create=False)` trả về speaker `"Event Speaker"` | `get_display_name(event=event, allow_empty=False)` | Gọi `get_speaker(event, create=False)` và trả về `"Event Speaker"` | Đúng như kết quả mong đợi | Pass |
| V2-300-BB-04 | `self._speaker`: P2; `event`: P2; `get_speaker`: P2; `allow_empty`: P2 | `self._speaker=None`, `user.get_speaker(event, create=False)` trả về `None`, `user` trả về `""` khi `allow_empty=True` | `get_display_name(event=event, allow_empty=True)` | Gọi `get_speaker(event, create=False)`, fallback sang `self.user.get_display_name(allow_empty=True)` và trả về `""` | Đúng như kết quả mong đợi | Pass |
| V2-300-BB-05 | `self._speaker`: P2; `event`: P1; `allow_empty`: P1 | `self._speaker=None`, `self.user` có tên `"User Only"` | `get_display_name(event=None, allow_empty=False)` | Không gọi `get_speaker`, trả về `"User Only"` | Đúng như kết quả mong đợi | Pass |
