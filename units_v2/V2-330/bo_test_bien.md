# U371 · `AccessCodeView.get_context_data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 766–774)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U371_AccessCodeView_get_context_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `state của submission dùng access code`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `self.action`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `state của submission dùng access code` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số submission: 0, 1 | Xét biên mạnh (OFAT) |
| `self.action` | date (YYYY-MM-DD) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U371-BB-04 | Biên | số submission: 0 | AC chưa được dùng | GET chi tiết AC (action update) | context['submissions'] rỗng | Đúng như kết quả mong đợi | Pass |
| U371-BB-05 | Cận biên | số submission: 1 | AC dùng bởi đúng S1 (submitted) | GET chi tiết AC (action update) | context['submissions'] chỉ chứa S1 | Đúng như kết quả mong đợi | Pass |
