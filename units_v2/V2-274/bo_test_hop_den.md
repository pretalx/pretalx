# Bộ kiểm thử Hộp đen hợp nhất — V2-274 (`CRUDView.get_form_kwargs`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_274_CRUDView_get_form_kwargs.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.request.event`, `self.form_class`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.request.event` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có event khác None (có event.locales); P2: None hoặc không có thuộc tính event | không có | không có biên số – chỉ phân hoạch |
| `self.form_class` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: lớp con của PretalxI18nModelForm; P2: lớp khác không kế thừa PretalxI18nModelForm | P3: không phải type (khi event khác None) → TypeError | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-274-BB-01` | Phân hoạch | event: P1; form_class: P1 | event = SimpleNamespace(locales=["en", "de"]), SubForm(PretalxI18nModelForm) | CRUDView.get_form_kwargs(self_gia) | Trả về {"locales": ["en", "de"], "event": event} | Đúng như kết quả mong đợi | **Pass** |
| `V2-274-BB-02` | Phân hoạch | event: P2; form_class: P1 | request không có event, SubForm(PretalxI18nModelForm) | CRUDView.get_form_kwargs(self_gia) | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-274-BB-03` | Phân hoạch | event: P1; form_class: P2 | event khác None, PlainForm không kế thừa PretalxI18nModelForm | CRUDView.get_form_kwargs(self_gia) | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-274-BB-04` | Phân hoạch | event: P1; form_class: P3 | event khác None, form_class = None | CRUDView.get_form_kwargs(self_gia) | Ném TypeError | Đúng như kết quả mong đợi | **Pass** |
