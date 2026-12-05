# Kiểm thử Hộp đen hợp nhất — V2-274 (`CRUDView.get_form_kwargs`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_274_CRUDView_get_form_kwargs.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.event | P1: có event khác None (có event.locales); P2: None hoặc không có thuộc tính event | không có |
| Self.form_class | P1: lớp con của PretalxI18nModelForm; P2: lớp khác không kế thừa PretalxI18nModelForm | P3: không phải type (khi event khác None) → TypeError |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-274-BB-01` | Phân hoạch | event: P1; form_class: P1 | event = SimpleNamespace(locales=["en", "de"]), SubForm(PretalxI18nModelForm) | CRUDView.get_form_kwargs(self_gia) | Trả về {"locales": ["en", "de"], "event": event} | Đúng như kết quả mong đợi | **Pass** |
| `V2-274-BB-02` | Phân hoạch | event: P2; form_class: P1 | request không có event, SubForm(PretalxI18nModelForm) | CRUDView.get_form_kwargs(self_gia) | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-274-BB-03` | Phân hoạch | event: P1; form_class: P2 | event khác None, PlainForm không kế thừa PretalxI18nModelForm | CRUDView.get_form_kwargs(self_gia) | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-274-BB-04` | Phân hoạch | event: P1; form_class: P3 | event khác None, form_class = None | CRUDView.get_form_kwargs(self_gia) | Ném TypeError | Đúng như kết quả mong đợi | **Pass** |
