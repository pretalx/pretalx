# V2-327 · `CfPQuestionRemind.form_valid` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 594–618)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_327_CfPQuestionRemind_form_valid.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `form.get_speakers(...)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `form.cleaned_data["questions"]`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `form.get_speakers(...)` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số diễn giả `len(people)` (biên vòng lặp): 0, 1, 2 | Xét biên mạnh (OFAT) |
| `form.cleaned_data["questions"]` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-327-BB-05 | Biên | `len(people) = 0` (vòng lặp 0 lần) | `people = []` | `view.form_valid(form)` | `save_draft` gọi 0 lần, trả về `super().form_valid(form)` | Đúng như kết quả mong đợi | Pass |
| V2-327-BB-06 | Cận biên | `len(people) = 1` (vòng lặp 1 lần) | `people = [p1]` đều thiếu 1 câu hỏi | `view.form_valid(form)` | `save_draft` gọi đúng 1 lần cho `[p1]` | Đúng như kết quả mong đợi | Pass |
| V2-327-BB-07 | Cận biên | `len(people) = 2` (vòng lặp 2 lần) | `people = [p1, p2]` đều thiếu câu hỏi | `view.form_valid(form)` | `save_draft` gọi đúng 2 lần (lần lượt `[p1]` và `[p2]`) | Đúng như kết quả mong đợi | Pass |
