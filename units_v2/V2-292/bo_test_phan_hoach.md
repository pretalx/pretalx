# V2-292 · `BaseEventExtraLinkFormSet.get_queryset` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 424–427)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_292_BaseEventExtraLinkFormSet_get_queryset.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self._queryset` (trạng thái cache trên `self`)`, ``self.role``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self._queryset` (trạng thái cache trên `self`) | P1: chưa có thuộc tính `_queryset` → truy vấn `super().get_queryset().filter(role=self.role)` và lưu cache; P2: đã có thuộc tính `_queryset` → trả về trực tiếp cache, không gọi `super().get_queryset()` | không có | không có biên số – chỉ phân hoạch |
| `self.role` | P1: giá trị vai trò hợp lệ (ví dụ `"header"`, `"footer"`) → truyền vào `filter(role=self.role)` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-292-BB-01 | self._queryset: P1; self.role: P1 | `obj` chưa có `_queryset`, `obj.role = "header"`; stub `BaseInlineFormSet.get_queryset` trả về `base_qs` | `obj.get_queryset()` | Gọi `base_qs.filter(role="header")`, gán kết quả vào `obj._queryset` và trả về kết quả đó | Đúng như kết quả mong đợi | Pass |
| V2-292-BB-02 | self._queryset: P2; self.role: P1 | `obj` đã có `obj._queryset = cached_qs`, `obj.role = "footer"`; stub `BaseInlineFormSet.get_queryset` theo dõi số lần gọi | `obj.get_queryset()` | Trả về đúng `cached_qs`; không gọi `BaseInlineFormSet.get_queryset` | Đúng như kết quả mong đợi | Pass |
