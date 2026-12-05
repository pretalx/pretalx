# V2-075 · `GenerateCode.save` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 358–377)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_075_GenerateCode_save.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``kwargs["update_fields"]``, `Số lần `IntegrityError` liên tiếp khi `super().save()``, ``getattr(self, self.code_property, None)``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``kwargs["update_fields"]``, `Số lần `IntegrityError` liên tiếp khi `super().save()``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `getattr(self, self.code_property, None)` | P1: đã có mã (truthy, vd `"EXIST1"`) → lưu trực tiếp; P2: chưa có mã (`None` hoặc `""`) → sinh mã với retry | không có | không có biên số – chỉ phân hoạch |
| `kwargs["update_fields"]` | P1: không truyền `"update_fields"`; P2: truyền `"update_fields"` (vd `["name"]`) → hợp nhất thêm `self.code_property` | không có | độ dài `update_fields`: 0 (`[]`), 1 (`["name"]`) |
| Số lần `IntegrityError` liên tiếp khi `super().save()` | P1: 0 lần (thành công ngay lần 1); P2: 1–2 lần (reset mã thành `None` và thử lại thành công) | P3: >= 3 lần (lần 3 `attempt == 2` vẫn lỗi → ném lại `IntegrityError`) | 0, 1, 2 (biên thành công tối đa), 3 (cận biên vượt ngưỡng) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-075-BB-01 | code: P1; update_fields: P1; IntegrityError: P1 | Đối tượng `GenerateCode` có `code="EXIST1"`, `code_property="code"` | `obj.save(force_insert=True)` | Gọi thẳng `super().save(force_insert=True)`, không gọi `assign_code()`, giữ nguyên `code="EXIST1"` | Đúng như kết quả mong đợi | Pass |
| V2-075-BB-02 | code: P2; update_fields: P1; IntegrityError: P1 | Đối tượng có `code=None`, `super().save()` thành công lần đầu | `obj.save()` | Gọi `assign_code()` 1 lần, gọi `super().save()` trong `transaction.atomic()` và trả về kết quả | Đúng như kết quả mong đợi | Pass |
| V2-075-BB-03 | code: P2; update_fields: P2; IntegrityError: P1 | Đối tượng có `code=None`, `super().save()` thành công lần đầu | `obj.save(update_fields=["title"])` | `kwargs["update_fields"]` trở thành `{"code", "title"}`, gọi `assign_code()` 1 lần và lưu thành công | Đúng như kết quả mong đợi | Pass |
| V2-075-BB-04 | code: P2; update_fields: P1; IntegrityError: P2 | Đối tượng có `code=None`, `super().save()` ném `IntegrityError` 1 lần rồi thành công | `obj.save()` | Lần 1 reset `code=None`, lần 2 gọi `assign_code()` lại và trả về kết quả thành công | Đúng như kết quả mong đợi | Pass |
| V2-075-BB-05 | code: P2; update_fields: P1; IntegrityError: P3 | Đối tượng có `code=None`, `super().save()` ném `IntegrityError` cả 3 lần | `obj.save()` | Gọi `assign_code()` 3 lần và ném lại `IntegrityError` ở lần thử thứ 3 | Đúng như kết quả mong đợi | Pass |
