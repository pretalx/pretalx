# V2-055 · `FileCleanupMixin.save` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 221–243)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_055_FileCleanupMixin_save.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``kwargs["update_fields"]``, ``pre_save_instance` (truy vấn DB)`, ``self._state.adding``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``kwargs["update_fields"]``, ``pre_save_instance` (truy vấn DB)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self._state.adding` | P1: `True` (bản ghi mới → bỏ qua cleanup); P2: `False` (cập nhật) | — | không có biên (`bool`) |
| `kwargs["update_fields"]` | P1: `None`/rỗng (kiểm tra tất cả `_file_fields`); P2: không giao với `_file_fields` (bỏ qua cleanup); P3: có giao với `_file_fields` (kiểm tra cleanup) | — | số phần tử `update_fields` (0 vs 1) |
| `pre_save_instance` (truy vấn DB) | P1: tồn tại, `old_value` khác `new_value.path` → gọi `_schedule_file_cleanup`; P2: tồn tại, `old_value` là `None` hoặc cùng `path` hoặc `new_value` là `None` → không cleanup; P3: ném `ObjectDoesNotExist` → gọi `super().save` trực tiếp | — | số trường trong `self._file_fields` (0, 1, 2) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-055-BB-01 | adding: P1 | `_state.adding=True` | `save()` | Gọi `super().save()`, không gọi `objects.get` hay `_schedule_file_cleanup` | Đúng như kết quả mong đợi | Pass |
| V2-055-BB-02 | adding: P2; update_fields: P2 | `_state.adding=False`, `_file_fields=("avatar",)` | `save(update_fields=["name"])` | Gọi `super().save()`, không gọi `objects.get` hay `_schedule_file_cleanup` | Đúng như kết quả mong đợi | Pass |
| V2-055-BB-03 | adding: P2; update_fields: P3; pre_save: P1 | `old.avatar.path="/old.png"`, `new.avatar.path="/new.png"` | `save(update_fields=["avatar"])` | Gọi `super().save()` và `_schedule_file_cleanup(field="avatar", path="/old.png")` | Đúng như kết quả mong đợi | Pass |
| V2-055-BB-04 | adding: P2; update_fields: P1; pre_save: P2 | `old.avatar.path="/same.png"`, `new.avatar.path="/same.png"` | `save()` | Gọi `super().save()`, không gọi `_schedule_file_cleanup` | Đúng như kết quả mong đợi | Pass |
| V2-055-BB-05 | adding: P2; update_fields: P1; pre_save: P3 | `objects.get` ném `ObjectDoesNotExist` | `save()` | Gọi `super().save()`, không gọi `_schedule_file_cleanup` | Đúng như kết quả mong đợi | Pass |
