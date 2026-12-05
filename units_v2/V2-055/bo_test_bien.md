# V2-055 · `FileCleanupMixin.save` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 221–243)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_055_FileCleanupMixin_save.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``kwargs["update_fields"]``, ``pre_save_instance` (truy vấn DB)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self._state.adding``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``kwargs["update_fields"]`` | date (YYYY-MM-DD) (`ε = 1 ngày`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử `update_fields` (0 vs 1) | Xét biên mạnh (OFAT) |
| ``pre_save_instance` (truy vấn DB)` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số trường trong `self._file_fields` (0, 1, 2) | Xét biên mạnh (OFAT) |
| ``self._state.adding`` | bool | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-055-BB-06 | Biên | `self._file_fields` độ dài 0 (`()`) | `_state.adding=False`, `_file_fields=()` | `save()` | Gọi `super().save()`, 0 lần cleanup | Đúng như kết quả mong đợi | Pass |
| V2-055-BB-07 | Cận biên | `self._file_fields` độ dài 1 (thay đổi path) | `_file_fields=("f1",)`, `old.f1.path="/a"`, `new.f1.path="/b"` | `save()` | Gọi `_schedule_file_cleanup` đúng 1 lần cho `"f1"` | Đúng như kết quả mong đợi | Pass |
| V2-055-BB-08 | Cận biên | `self._file_fields` độ dài 2 (cả 2 thay đổi path) | `_file_fields=("f1", "f2")`, cả 2 đổi path | `save()` | Gọi `_schedule_file_cleanup` đúng 2 lần cho `"f1"` và `"f2"` | Đúng như kết quả mong đợi | Pass |
| V2-055-BB-09 | Biên | `update_fields=[]` (độ dài 0, falsy) | `_file_fields=("f1",)`, `old.f1.path="/a"`, `new.f1.path="/b"` | `save(update_fields=[])` | Không bỏ qua cleanup; gọi `_schedule_file_cleanup` cho `"f1"` | Đúng như kết quả mong đợi | Pass |
