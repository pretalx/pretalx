# U013 · `WriteSessionMailForm.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 169–248)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U013_WriteSessionMailForm_clean.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `cleaned_data['submissions']`, `cleaned_data['speakers']`, `event.current_schedule`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `has_filters`, `tổ hợp người nhận`, `managed_recipients`, `Input [self] → speaker.effective_email`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `cleaned_data['submissions']` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số code: 0, 1 | Xét biên mạnh (OFAT) |
| `cleaned_data['speakers']` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | 0, 1 | Xét biên mạnh (OFAT) |
| `event.current_schedule` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số slot: 0, 1, 2 | Xét biên mạnh (OFAT) |
| `has_filters` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `tổ hợp người nhận` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `managed_recipients` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `Input [self] → speaker.effective_email` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U013-BB-05 | Biên | submissions: 1 code; has_filters P2 | sub B code='ABC' speaker S3 | submissions=['ABC'] | _recipients==[{'submission':B,'speaker':S3}] | Đúng như kết quả mong đợi | Pass |
| U013-BB-06 | Biên | speakers: 1 | - | speakers=[S4] | _recipients==[{'speaker':S4}] | Đúng như kết quả mong đợi | Pass |
| U013-BB-07 | Biên | schedule P2: 1 slot visible | current_schedule có slot X (is_visible=True) của sub A | has_filters=True (A, speaker S1) | _recipients==[{'submission':A,'slot':X,'speaker':S1}] | Đúng như kết quả mong đợi | Pass |
| U013-BB-08 | Cận biên | schedule P2: 2 slot | A có 2 slot visible X,Y; speaker S1 | has_filters=True | 2 entry: (A,X,S1), (A,Y,S1) | Đúng như kết quả mong đợi | Pass |
