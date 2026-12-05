# V2-075 · `GenerateCode.save` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 358–377)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_075_GenerateCode_save.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``kwargs["update_fields"]``, `Số lần `IntegrityError` liên tiếp khi `super().save()``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``getattr(self, self.code_property, None)``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``kwargs["update_fields"]`` | date (YYYY-MM-DD) (`ε = 1 ngày`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `update_fields`: 0 (`[]`), 1 (`["name"]`) | Xét biên mạnh (OFAT) |
| `Số lần `IntegrityError` liên tiếp khi `super().save()`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | 0, 1, 2 (biên thành công tối đa), 3 (cận biên vượt ngưỡng) | Xét biên mạnh (OFAT) |
| ``getattr(self, self.code_property, None)`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-075-BB-06 | Biên | Số lần `IntegrityError` = 0 (min, P1) | `code=None`, `super().save()` thành công ngay lần 1 | `obj.save()` | Thành công ở lần thử đầu tiên (`assign_code` gọi 1 lần) | Đúng như kết quả mong đợi | Pass |
| V2-075-BB-07 | Cận biên | Số lần `IntegrityError` = 1 (min+1, P2) | `code=None`, `super().save()` lỗi 1 lần rồi thành công | `obj.save()` | Thành công ở lần thử thứ 2 (`assign_code` gọi 2 lần) | Đúng như kết quả mong đợi | Pass |
| V2-075-BB-08 | Biên | Số lần `IntegrityError` = 2 (max thành công, P2) | `code=None`, `super().save()` lỗi 2 lần rồi thành công ở lần 3 (`attempt == 2`) | `obj.save()` | Thành công ở lần thử thứ 3 (`assign_code` gọi 3 lần) | Đúng như kết quả mong đợi | Pass |
| V2-075-BB-09 | Cận biên | Số lần `IntegrityError` = 3 (max+1, P3) | `code=None`, `super().save()` lỗi cả 3 lần | `obj.save()` | Ném `IntegrityError` ở lần thử thứ 3 (`assign_code` gọi 3 lần) | Đúng như kết quả mong đợi | Pass |
| V2-075-BB-10 | Biên | `len(update_fields)` = 0 (min, P2) | `code=None`, `super().save()` thành công | `obj.save(update_fields=[])` | `kwargs["update_fields"] == {"code"}` | Đúng như kết quả mong đợi | Pass |
| V2-075-BB-11 | Cận biên | `len(update_fields)` = 1 (min+1, P2) | `code=None`, `super().save()` thành công | `obj.save(update_fields=["name"])` | `kwargs["update_fields"] == {"code", "name"}` | Đúng như kết quả mong đợi | Pass |
