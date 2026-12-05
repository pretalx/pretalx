# V2-139 · `FormFlowStep.get_files` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 241–260)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_139_FormFlowStep_get_files.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.cfp_session["files"][self.identifier]``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.file_storage.open(tmp_name)``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.cfp_session["files"][self.identifier]`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số mục `len(saved_files)` = 0 (biên dưới), 1 (cận biên), 2 (cận biên) | Xét biên mạnh (OFAT) |
| ``self.file_storage.open(tmp_name)`` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-139-BB-06 | Biên | `len(saved_files) = 0` (min, vòng lặp 0 lần) | `cfp_session={"files": {"info": {}}}` | `FormFlowStep.get_files(step)` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-139-BB-07 | Cận biên | `len(saved_files) = 1` (min+1, vòng lặp 1 lần, hợp lệ) | `saved_files` có 1 mục `"f1"` mở thành công | `FormFlowStep.get_files(step)` | Trả về dict độ dài 1 chứa khóa `"f1"` (`UploadedFile`) | Đúng như kết quả mong đợi | Pass |
| V2-139-BB-08 | Cận biên | `len(saved_files) = 2` (min+2, vòng lặp 2 lần, 1 hợp lệ + 1 mất) | `saved_files` có 2 mục `"f1"` (tồn tại) và `"f2"` (`FileNotFoundError`) | `FormFlowStep.get_files(step)` | Trả về dict độ dài 1 chứa `"f1"`; `cfp_session["files"]["info"]` còn 1 khóa `"f1"` | Đúng như kết quả mong đợi | Pass |
