# V2-060 · `FormSignalMixin.extra_forms` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/views/generic.py` (dòng 76–92)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_060_FormSignalMixin_extra_forms.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``signal.send_robust(...)` responses`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.extra_forms_signal``, ``self.request``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``signal.send_robust(...)` responses` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử `responses` (0, 1, 2); độ dài `response` khi là `list` (0, 1, 2) | Xét biên mạnh (OFAT) |
| ``self.extra_forms_signal`` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``self.request`` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-060-BB-06 | Biên | `send_robust` trả về 0 phần tử (`[]`) | `responses=[]` | `view.extra_forms` | Trả về `[]` (vòng lặp 0 lần) | Đúng như kết quả mong đợi | Pass |
| V2-060-BB-07 | Cận biên | `send_robust` trả về 1 phần tử | `responses=[(r1, "f1")]` | `view.extra_forms` | Trả về `["f1"]` (vòng lặp 1 lần) | Đúng như kết quả mong đợi | Pass |
| V2-060-BB-08 | Cận biên | `send_robust` trả về 2 phần tử | `responses=[(r1, "f1"), (r2, "f2")]` | `view.extra_forms` | Trả về `["f1", "f2"]` (vòng lặp 2 lần) | Đúng như kết quả mong đợi | Pass |
| V2-060-BB-09 | Biên | `response` là `list` độ dài 0 (`[]`) | `responses=[(r1, [])]` | `view.extra_forms` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-060-BB-10 | Cận biên | `response` là `list` độ dài 1 (`["f1"]`) | `responses=[(r1, ["f1"])]` | `view.extra_forms` | Trả về `["f1"]` | Đúng như kết quả mong đợi | Pass |
| V2-060-BB-11 | Cận biên | `response` là `list` độ dài 2 (`["f1", "f2"]`) | `responses=[(r1, ["f1", "f2"])]` | `view.extra_forms` | Trả về `["f1", "f2"]` | Đúng như kết quả mong đợi | Pass |
