# V2-291 · `BaseEventExtraLinkFormSet.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 414–418)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_291_BaseEventExtraLinkFormSet___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``kwargs["event"]``, ``*args, **kwargs` (khác `"event"`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `kwargs["event"]` | P1: đối tượng `Event` hợp lệ (truthy, có `.locales`) → gán `self.event` và đặt `kwargs["locales"] = event.locales`; P2: `None` hoặc không truyền khóa `"event"` → gán `self.event = None`, không thêm `locales` vào `kwargs` | không có | không có biên số – chỉ phân hoạch |
| `*args, **kwargs` (khác `"event"`) | P1: các tham số bất kỳ → được chuyển nguyên vẹn tới `super().__init__` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-291-BB-01 | event: P1; kwargs: P1 | Stub `I18nFormSetMixin.__init__` ghi nhận `args, kwargs` | `BaseEventExtraLinkFormSet.__init__(obj, event=stub(locales=["en", "vi"]), prefix="links")` | `obj.event` là `event`; `super().__init__` nhận `locales=["en", "vi"]`, `prefix="links"`, không chứa khóa `"event"` | Đúng như kết quả mong đợi | Pass |
| V2-291-BB-02 | event: P2 (không truyền); kwargs: P1 | Stub `I18nFormSetMixin.__init__` ghi nhận `args, kwargs` | `BaseEventExtraLinkFormSet.__init__(obj, prefix="links")` | `obj.event is None`; `super().__init__` nhận `prefix="links"`, không có khóa `"locales"` và `"event"` | Đúng như kết quả mong đợi | Pass |
| V2-291-BB-03 | event: P2 (`event=None`); kwargs: P1 | Stub `I18nFormSetMixin.__init__` ghi nhận `args, kwargs` | `BaseEventExtraLinkFormSet.__init__(obj, event=None, locales=["de"])` | `obj.event is None`; `super().__init__` giữ nguyên `locales=["de"]`, không chứa khóa `"event"` | Đúng như kết quả mong đợi | Pass |
