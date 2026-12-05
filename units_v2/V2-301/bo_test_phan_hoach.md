# V2-301 · `Recipient.get_locale_for_event` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/recipient.py` (dòng 57–60)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_301_Recipient_get_locale_for_event.py`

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
