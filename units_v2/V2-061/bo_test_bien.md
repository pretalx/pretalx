# V2-061 · `PermissionRequired.permission_action` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 175–189)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_061_PermissionRequired_permission_action.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `self.kwargs`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `self.create_permission_required`, `self._check_permission(create_perm)`, `self._check_permission(write_perm)`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `self.kwargs` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số khóa không phải pk/code trong kwargs: 0 ({}) và 1 ({'event': 'demo'}) | Xét biên mạnh (OFAT) |
| `self.create_permission_required` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `self._check_permission(create_perm)` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `self._check_permission(write_perm)` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-061-BB-08 | Biên | len(self.kwargs) == 0 (rỗng, falsy) | create_permission_required=None, write_permission_required='event.update', _check_permission('event.update')=True | kwargs={} | Trả về 'edit' | Đúng như kết quả mong đợi | Pass |
| V2-061-BB-09 | Cận biên | len(self.kwargs) == 1 (khác rỗng, không chứa pk/code) | create_permission_required=None, write_permission_required='event.update', _check_permission('event.update')=True | kwargs={'event': 'demo'} | Trả về 'create' | Đúng như kết quả mong đợi | Pass |
