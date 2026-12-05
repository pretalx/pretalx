# U017 · `render_diff` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/text/diff.py` (dòng 88–155)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U017_render_diff.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `threshold`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `old_value/new_value`, `markdown`, `nội dung`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `threshold` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | len = threshold-1, threshold, threshold+1 | Xét biên mạnh (OFAT) |
| `old_value/new_value` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `markdown` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `nội dung` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U017-BB-08 | Biên | threshold: len = threshold (P2) | - | render_diff('a'*10, 'b'*9, threshold=10) | is_diff True | Đúng như kết quả mong đợi | Pass |
| U017-BB-09 | Cận biên | threshold: len = threshold-1 | - | render_diff('a'*9, 'b'*9, threshold=10) | Trả về {'is_diff': False} | Đúng như kết quả mong đợi | Pass |
| U017-BB-10 | Cận biên | threshold: len = threshold+1 | - | render_diff('a'*11, 'b'*11, threshold=10) | is_diff True | Đúng như kết quả mong đợi | Pass |
