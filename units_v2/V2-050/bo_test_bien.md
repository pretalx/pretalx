# U071 · `ProfilePictureWidget.picture_options` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 700–745)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U071_ProfilePictureWidget_picture_options.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `Input [self] → event_count của từng ảnh`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `current_picture`, `user / upload_only`, `avatar rỗng`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `Input [self] → event_count của từng ảnh` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | 0, 1, 2 | Xét biên mạnh (OFAT) |
| `current_picture` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `user / upload_only` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `avatar rỗng` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U071-BB-07 | Biên | event_count=0 | user có ảnh pk=5 không gắn speaker | widget.picture_options | other_pictures[0]['label']='' | Đúng như kết quả mong đợi | Pass |
| U071-BB-08 | Cận biên | event_count=1 | ảnh gắn 1 speaker profile của event 'PyCon' | widget.picture_options | label='PyCon' | Đúng như kết quả mong đợi | Pass |
| U071-BB-09 | Cận biên | event_count=2 | ảnh dùng ở 2 event | widget.picture_options | label='2 events' | Đúng như kết quả mong đợi | Pass |
