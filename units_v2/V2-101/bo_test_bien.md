# U112 · `AnswerSerializer.validate` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/api/serializers/question.py` (dòng 274–297)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U112_AnswerSerializer_validate.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `data['options'] – số phần tử khác nhau (len(set))`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `Input [self, data] → question (data hoặc fallback instance)`, `Input [self, data] → question.variant`, `data['answer_file'] (đuôi file)`, `Input [self, data] → question.allowed_file_types`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `data['options'] – số phần tử khác nhau (len(set))` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | min=2,max=4: count 1, 2, 3, 4, 5; thêm 0 | Xét biên mạnh (OFAT) |
| `Input [self, data] → question (data hoặc fallback instance)` | date (YYYY-MM-DD) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `Input [self, data] → question.variant` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `data['answer_file'] (đuôi file)` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `Input [self, data] → question.allowed_file_types` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U112-BB-08 | Biên | options: P1 / min (count=2) | Question MULTIPLE min_options=2, max_options=4, có option o1..o5 | options=[o1,o2] | Trả về data | Đúng như kết quả mong đợi | Pass |
| U112-BB-09 | Biên | options: P1 / max (count=4) | như trên | options=[o1,o2,o3,o4] | Trả về data | Đúng như kết quả mong đợi | Pass |
| U112-BB-10 | Biên | options: P2 / count=0 | MULTIPLE min_options=None, max_options=None | options=[] | Trả về data (không kiểm tra số lượng) | Đúng như kết quả mong đợi | Pass |
| U112-BB-11 | Cận biên | options: P3 / min-1 (count=1) | Question MULTIPLE min_options=2, max_options=4, có option o1..o5 | options=[o1] | ValidationError {'options': [... 'You selected 1 options.']} | Đúng như kết quả mong đợi | Pass |
| U112-BB-12 | Cận biên | options: P4 / max+1 (count=5) | như trên | options=[o1,o2,o3,o4,o5] | ValidationError {'options': [... 'You selected 5 options.']} | Đúng như kết quả mong đợi | Pass |
