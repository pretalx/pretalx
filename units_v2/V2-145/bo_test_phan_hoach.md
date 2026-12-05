# V2-145 · `JsonSubfieldMixin.save` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/mixins.py` (dòng 82–94)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_145_JsonSubfieldMixin_save.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``super().save` (lớp cha trong MRO)`, ``kwargs["commit"]``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `super().save` (lớp cha trong MRO) | P1: lớp cha có `save` → gọi `super().save(*args, **kwargs)` lấy `instance`; P2: lớp cha không có `save` → lấy `self.instance` | — | không có biên số |
| `kwargs["commit"]` | P1: không truyền (mặc định `True`) → gọi `instance.save()`; P2: `commit=True` → gọi `instance.save()`; P3: `commit=False` → không gọi `instance.save()` | — | kiểu `bool` – không có biên |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-145-BB-01 | `super().save`: P1 (có); `commit`: P1 (mặc định `True`) | Lớp con `(JsonSubfieldMixin, BaseWithSave)`, `BaseWithSave.save` trả về `inst` | `form.save("arg1", extra=1)` | Gọi `super().save("arg1", extra=1)`, gọi `_apply_json_subfields()`, gọi `inst.save()`, trả về `inst` | Đúng như kết quả mong đợi | Pass |
| V2-145-BB-02 | `super().save`: P1 (có); `commit`: P3 (`False`) | Lớp con `(JsonSubfieldMixin, BaseWithSave)`, `BaseWithSave.save` trả về `inst` | `form.save(commit=False)` | Gọi `super().save(commit=False)`, gọi `_apply_json_subfields()`, không gọi `inst.save()`, trả về `inst` | Đúng như kết quả mong đợi | Pass |
| V2-145-BB-03 | `super().save`: P2 (không có); `commit`: P2 (`True`) | Lớp con chỉ kế thừa `JsonSubfieldMixin`, có `self.instance = inst` | `form.save(commit=True)` | Không gọi `super().save`, gọi `_apply_json_subfields()`, gọi `inst.save()`, trả về `inst` | Đúng như kết quả mong đợi | Pass |
| V2-145-BB-04 | `super().save`: P2 (không có); `commit`: P3 (`False`) | Lớp con chỉ kế thừa `JsonSubfieldMixin`, có `self.instance = inst` | `form.save(commit=False)` | Không gọi `super().save`, gọi `_apply_json_subfields()`, không gọi `inst.save()`, trả về `inst` | Đúng như kết quả mong đợi | Pass |
