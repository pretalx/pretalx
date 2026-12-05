# Kiểm thử Hộp đen hợp nhất — V2-291 (`BaseEventExtraLinkFormSet.__init__`)

- **File nguồn:** `src/pretalx/event/interfaces/forms/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_291_BaseEventExtraLinkFormSet___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tham số bổ sung['event'] | P1: đối tượng Event hợp lệ (truthy, có .locales) → gán self.event và đặt kwargs['locales'] = event.locales; P2: None hoặc không truyền khóa 'event' → gán self.event = None, không thêm locales vào kwargs | không có |
| *args, **tham số bổ sung (khác 'event') | P1: các tham số bất kỳ → được chuyển nguyên vẹn tới super().__init__ | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-291-BB-01` | Phân hoạch | event: P1; kwargs: P1 | Stub I18nFormSetMixin.__init__ ghi nhận args, kwargs | BaseEventExtraLinkFormSet.__init__(obj, event=stub(locales=['en', 'vi']), prefix='links') | obj.event là event; super().__init__ nhận locales=['en', 'vi'], prefix='links', không chứa khóa 'event' | Đúng như kết quả mong đợi | **Pass** |
| `V2-291-BB-02` | Phân hoạch | event: P2 (không truyền); kwargs: P1 | Stub I18nFormSetMixin.__init__ ghi nhận args, kwargs | BaseEventExtraLinkFormSet.__init__(obj, prefix='links') | obj.event is None; super().__init__ nhận prefix='links', không có khóa 'locales' và 'event' | Đúng như kết quả mong đợi | **Pass** |
| `V2-291-BB-03` | Phân hoạch | event: P2 (event=None); kwargs: P1 | Stub I18nFormSetMixin.__init__ ghi nhận args, kwargs | BaseEventExtraLinkFormSet.__init__(obj, event=None, locales=['de']) | obj.event is None; super().__init__ giữ nguyên locales=['de'], không chứa khóa 'event' | Đúng như kết quả mong đợi | **Pass** |
