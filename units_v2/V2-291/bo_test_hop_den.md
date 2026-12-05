# Bộ kiểm thử Hộp đen hợp nhất — V2-291 (`BaseEventExtraLinkFormSet.__init__`)

- **File nguồn:** `src/pretalx/event/interfaces/forms/event.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_291_BaseEventExtraLinkFormSet___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `kwargs['event']`, `*args, **kwargs (khác 'event')`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `kwargs['event']` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng Event hợp lệ (truthy, có .locales) → gán self.event và đặt kwargs['locales'] = event.locales; P2: None hoặc không truyền khóa 'event' → gán self.event = None, không thêm locales vào kwargs | không có | không có biên số – chỉ phân hoạch |
| `*args, **kwargs (khác 'event')` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: các tham số bất kỳ → được chuyển nguyên vẹn tới super().__init__ | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-291-BB-01` | Phân hoạch | event: P1; kwargs: P1 | Stub I18nFormSetMixin.__init__ ghi nhận args, kwargs | BaseEventExtraLinkFormSet.__init__(obj, event=stub(locales=['en', 'vi']), prefix='links') | obj.event là event; super().__init__ nhận locales=['en', 'vi'], prefix='links', không chứa khóa 'event' | Đúng như kết quả mong đợi | **Pass** |
| `V2-291-BB-02` | Phân hoạch | event: P2 (không truyền); kwargs: P1 | Stub I18nFormSetMixin.__init__ ghi nhận args, kwargs | BaseEventExtraLinkFormSet.__init__(obj, prefix='links') | obj.event is None; super().__init__ nhận prefix='links', không có khóa 'locales' và 'event' | Đúng như kết quả mong đợi | **Pass** |
| `V2-291-BB-03` | Phân hoạch | event: P2 (event=None); kwargs: P1 | Stub I18nFormSetMixin.__init__ ghi nhận args, kwargs | BaseEventExtraLinkFormSet.__init__(obj, event=None, locales=['de']) | obj.event is None; super().__init__ giữ nguyên locales=['de'], không chứa khóa 'event' | Đúng như kết quả mong đợi | **Pass** |
