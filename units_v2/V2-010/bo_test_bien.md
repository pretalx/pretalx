# U032 · `LogMixin.log_action` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 71–120)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U032_LogMixin_log_action.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `old_data/new_data`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `self._state.adding / self.pk`, `action`, `data`, `person/orga/content_object`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `old_data/new_data` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số changes: 0, 1 | Xét biên mạnh (OFAT) |
| `self._state.adding / self.pk` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `action` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `data` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `person/orga/content_object` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U032-BB-08 | Biên | old_data/new_data: P3 / số changes = 0; data: P1 (None) | Submission đã lưu | sub.log_action('.update', old_data={'title':'A'}, new_data={'title':'A'}) | Trả về None; không tạo log | Đúng như kết quả mong đợi | Pass |
| U032-BB-09 | Biên | old_data/new_data: số changes = 0; data: P2 | Submission đã lưu | sub.log_action('.update', data={'note':'x'}, old_data={'t':'A'}, new_data={'t':'A'}) | Tạo log với data=={'note':'x'} (không có khóa 'changes') | Đúng như kết quả mong đợi | Pass |
| U032-BB-10 | Cận biên | old_data/new_data: số changes = 1 | Submission đã lưu | sub.log_action('.update', old_data={'title':'A'}, new_data={'title':'B'}) | ActivityLog.data=={'changes':{'title':{'old':'A','new':'B'}}} | Đúng như kết quả mong đợi | Pass |
