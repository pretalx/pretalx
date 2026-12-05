# V2-377 · `cfp_deadlines` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/cfp.py` (dòng 21–29)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_377_cfp_deadlines.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``submission_types_by_deadline(event)``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``event.cfp.deadline``, ``event.tz``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``submission_types_by_deadline(event)`` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số mốc hạn / loại đề xuất: 0 (biên dưới), 1 (cận biên), 2 (nhiều phần tử) | Xét biên mạnh (OFAT) |
| ``event.cfp.deadline`` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``event.tz`` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-377-BB-05 | Biên | `len(submission_types_by_deadline(event)) = 0` (biên dưới) | `cfp.deadline=None`, `tz=UTC` | `submission_types_by_deadline` trả `{}` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-377-BB-06 | Cận biên | `len(submission_types_by_deadline(event)) = 1`, `len(types) = 1` (min + 1) | `cfp.deadline=None`, `tz=UTC` | `submission_types_by_deadline` trả `{dt1: [st1]}` | `[(dt1, st1)]` | Đúng như kết quả mong đợi | Pass |
| V2-377-BB-07 | Cận biên | `len(submission_types_by_deadline(event)) = 2`, mỗi mốc có 1 loại (min + 2) | `cfp.deadline=None`, `tz=UTC` | `submission_types_by_deadline` trả `{dt1: [st1], dt2: [st2]}` | `[(dt1, st1), (dt2, st2)]` | Đúng như kết quả mong đợi | Pass |
