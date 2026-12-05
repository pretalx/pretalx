# V2-229 · `SubmissionsListView.drafts` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 249–259)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_229_SubmissionsListView_drafts.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `Danh sách bản nháp trả về từ truy vấn`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.request.event` & `self.request.user``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `Danh sách bản nháp trả về từ truy vấn` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử: `0` (biên), `1` và `2` (cận biên vòng lặp) | Xét biên mạnh (OFAT) |
| ``self.request.event` & `self.request.user`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-229-BB-03 | Biên | `len(drafts) == 0` (vòng lặp 0 lần) | stub truy vấn trả về `[]` | `view.drafts` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-229-BB-04 | Cận biên | `len(drafts) == 1` (vòng lặp 1 lần) | stub truy vấn trả về `[d1]` | `view.drafts` | Trả về `[d1]` với `d1.event is request.event` | Đúng như kết quả mong đợi | Pass |
| V2-229-BB-05 | Cận biên | `len(drafts) == 2` (vòng lặp 2 lần) | stub truy vấn trả về `[d1, d2]` | `view.drafts` | Trả về `[d1, d2]` với `d1.event is request.event` và `d2.event is request.event` | Đúng như kết quả mong đợi | Pass |
