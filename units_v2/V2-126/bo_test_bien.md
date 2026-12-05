# V2-126 · `QuestionOrgaForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 440–461)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_126_QuestionOrgaForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``event.submission_types.count()``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``instance.target` (`QuestionTarget`)`, ``event.has_active_tracks``, ``option_formset``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``event.submission_types.count()`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `count`: 0 (min, xóa field), 1 (min+1, giữ field), 2 | Xét biên mạnh (OFAT) |
| ``instance.target` (`QuestionTarget`)` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``event.has_active_tracks`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``option_formset`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-126-BB-05 | Biên | `event.submission_types.count()`: 0 (min — không có loại bài) | `target=SUBMISSION`, `has_active_tracks=True` | `submission_types.count() == 0` | Xóa `"submission_types"` khỏi `form.fields` | Đúng như kết quả mong đợi | Pass |
| V2-126-BB-06 | Cận biên | `event.submission_types.count()`: 1 (min+1 — ngưỡng bật field) | `target=SUBMISSION`, `has_active_tracks=True` | `submission_types.count() == 1` | Giữ `"submission_types"` và gán `queryset = event.submission_types.all()` | Đúng như kết quả mong đợi | Pass |
| V2-126-BB-07 | Cận biên | `event.submission_types.count()`: 2 (min+2) | `target=SUBMISSION`, `has_active_tracks=True` | `submission_types.count() == 2` | Giữ `"submission_types"` và gán `queryset = event.submission_types.all()` | Đúng như kết quả mong đợi | Pass |
