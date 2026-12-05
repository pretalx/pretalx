# U350 · `BaseEventExtraLinkFormSet.save_new` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 429–434)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U350_BaseEventExtraLinkFormSet_save_new.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `commit`, `self.role`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| commit | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| self.role | P1: role hợp lệ của formset (vd 'footer'/'header') | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U350-BB-01 | commit: P1; self.role: P1 | formset role='footer', form hợp lệ (label='Imprint', url='https://x.org') | save_new(form, commit=True) | Trả về instance có role='footer', pk khác None (đã lưu DB) | Đúng như kết quả mong đợi | Pass |
| U350-BB-02 | commit: P2; self.role: P1 | như trên | save_new(form, commit=False) | Trả về instance có role='footer', pk is None; DB không thêm bản ghi | Đúng như kết quả mong đợi | Pass |
