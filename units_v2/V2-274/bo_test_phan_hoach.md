# V2-274 · `CRUDView.get_form_kwargs` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 429–435)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_274_CRUDView_get_form_kwargs.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `self.request.event`, `self.form_class`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.request.event | P1: có `event` khác `None` (có `event.locales`); P2: `None` hoặc không có thuộc tính `event` | không có | không có biên số – chỉ phân hoạch |
| self.form_class | P1: lớp con của `PretalxI18nModelForm`; P2: lớp khác không kế thừa `PretalxI18nModelForm` | P3: không phải `type` (khi `event` khác `None`) → `TypeError` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-274-BB-01 | event: P1; form_class: P1 | `event = SimpleNamespace(locales=["en", "de"])`, `SubForm(PretalxI18nModelForm)` | `CRUDView.get_form_kwargs(self_gia)` | Trả về `{"locales": ["en", "de"], "event": event}` | Đúng như kết quả mong đợi | Pass |
| V2-274-BB-02 | event: P2; form_class: P1 | `request` không có `event`, `SubForm(PretalxI18nModelForm)` | `CRUDView.get_form_kwargs(self_gia)` | Trả về `{}` | Đúng như kết quả mong đợi | Pass |
| V2-274-BB-03 | event: P1; form_class: P2 | `event` khác `None`, `PlainForm` không kế thừa `PretalxI18nModelForm` | `CRUDView.get_form_kwargs(self_gia)` | Trả về `{}` | Đúng như kết quả mong đợi | Pass |
| V2-274-BB-04 | event: P1; form_class: P3 | `event` khác `None`, `form_class = None` | `CRUDView.get_form_kwargs(self_gia)` | Ném `TypeError` | Đúng như kết quả mong đợi | Pass |
