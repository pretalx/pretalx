# Bộ kiểm thử Hộp đen hợp nhất — V2-138 (`BaseCfPStep.get_prev_applicable`)

- **File nguồn:** `src/pretalx/cfp/flow/base.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_138_BaseCfPStep_get_prev_applicable.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self._previous (chuỗi bước trước) & is_applicable(request)` — Kiểu/bước: `domain / object (phân hoạch)`, `nom`: `giá trị hợp lệ mặc định (xem Precondition)`, Biên & cận biên: Độ sâu chuỗi _previous = 0, 1, 2 bước.
  - ``self._previous` (chuỗi bước trước) & `is_applicable(request)`` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: Độ sâu chuỗi `_previous` = 0, 1, 2 bước.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self._previous (chuỗi bước trước) & is_applicable(request)` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: không có _previous hoặc _previous=None; P2: _previous tồn tại và is_applicable(request)==True; P3: _previous tồn tại, is_applicable(request)==False, nhưng có bước trước nữa khả dụng; P4: _previous tồn tại, mọi bước trước đều có is_applicable(request)==False | Không áp dụng | Độ sâu chuỗi _previous = 0, 1, 2 bước |
| ``self._previous` (chuỗi bước trước) & `is_applicable(request)`` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | Độ sâu chuỗi `_previous` = 0, 1, 2 bước |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-138-BB-01` | Phân hoạch | _previous: P1 (không có thuộc tính _previous) | step = BaseCfPStep(event) chưa gắn _previous | step.get_prev_applicable(request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-138-BB-02` | Phân hoạch | _previous: P2 (is_applicable=True) | step._previous = prev1, prev1.is_applicable(request) -> True | step.get_prev_applicable(request) | Trả về prev1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-138-BB-03` | Phân hoạch | _previous: P3 (prev1 không khả dụng, prev2 khả dụng) | step._previous = prev1, prev1._previous = prev2, prev1.is_applicable=False, prev2.is_applicable=True | step.get_prev_applicable(request) | Trả về prev2 | Đúng như kết quả mong đợi | **Pass** |
| `V2-138-BB-04` | Phân hoạch | _previous: P4 (tất cả bước trước không khả dụng) | step._previous = prev1, prev1._previous = prev2, cả prev1 và prev2 có is_applicable=False | step.get_prev_applicable(request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-138-BB-05` | Biên | Độ sâu chuỗi _previous = 0 (_previous = None) | step._previous = None | step.get_prev_applicable(request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-138-BB-06` | Cận biên | Độ sâu chuỗi _previous = 1 (1 bước trước; khả dụng) | step._previous = s1, s1.is_applicable=True, s1._previous = None | step.get_prev_applicable(request) | Trả về s1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-138-BB-07` | Cận biên | Độ sâu chuỗi _previous = 2 (bước 1 không khả dụng; bước 2 khả dụng) | step._previous = s1 (False), s1._previous = s2 (True) | step.get_prev_applicable(request) | Trả về s2 | Đúng như kết quả mong đợi | **Pass** |
