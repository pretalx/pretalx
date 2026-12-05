# V2-301 · `Recipient.get_locale_for_event` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/recipient.py` (dòng 57–60)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_301_Recipient_get_locale_for_event.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self._speaker``, ``event``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self._speaker` | P1: đối tượng speaker khác `None` (có `effective_locale`) → trả về `self._speaker.effective_locale`; P2: `None` → ủy quyền sang `self.user.get_locale_for_event(event)` | không có | không có biên số – chỉ phân hoạch |
| `event` | P1: đối tượng `Event` truyền vào `get_locale_for_event` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-301-BB-01 | `self._speaker`: P1; `event`: P1 | `self._speaker.effective_locale = "de"`, `self.user` có `get_locale_for_event` | `get_locale_for_event(event)` | Trả về `"de"`, không gọi `self.user.get_locale_for_event` | Đúng như kết quả mong đợi | Pass |
| V2-301-BB-02 | `self._speaker`: P2; `event`: P1 | `self._speaker = None`, `self.user.get_locale_for_event(event)` trả về `"en"` | `get_locale_for_event(event)` | Gọi `self.user.get_locale_for_event(event)` và trả về `"en"` | Đúng như kết quả mong đợi | Pass |
