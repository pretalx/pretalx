# V2-126 · `QuestionOrgaForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 440–461)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_126_QuestionOrgaForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``event.submission_types.count()``, ``instance.target` (`QuestionTarget`)`, ``event.has_active_tracks``, ``option_formset``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``event.submission_types.count()``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `instance.target` (`QuestionTarget`) | P1: `QuestionTarget.SUBMISSION`; P2: `QuestionTarget.SPEAKER`; P3: `QuestionTarget.REVIEWER` | — | không có biên số – chỉ phân hoạch |
| `event.has_active_tracks` | P1: `True` (giữ `tracks` khi target là `SUBMISSION`); P2: `False` (xóa `tracks`) | — | không có biên số – chỉ phân hoạch |
| `event.submission_types.count()` | P1: `> 0` (giữ `submission_types` khi target là `SUBMISSION`); P2: `0` (xóa `submission_types`) | — | `count`: 0 (min, xóa field), 1 (min+1, giữ field), 2 |
| `option_formset` | P1: `None` (mặc định); P2: đối tượng formset | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-126-BB-01 | target: P1; has_active_tracks: P1; submission_types.count: P1; option_formset: P2 | `target=SUBMISSION`, `has_active_tracks=True`, `submission_types.count()=2` | `QuestionOrgaForm(event=event, option_formset=fs, instance=inst)` | Giữ `is_visible_to_reviewers`, `tracks` (queryset=`tracks.all()`), `submission_types` (queryset=`submission_types.all()`), `limit_teams.queryset=teams.all()`, `icon`/`identifier` không required, `option_formset is fs` | Đúng như kết quả mong đợi | Pass |
| V2-126-BB-02 | target: P1; has_active_tracks: P2; submission_types.count: P2; option_formset: P1 | `target=SUBMISSION`, `has_active_tracks=False`, `submission_types.count()=0` | `QuestionOrgaForm(event=event, instance=inst)` | Giữ `is_visible_to_reviewers`, xóa `tracks` và `submission_types`, `option_formset is None` | Đúng như kết quả mong đợi | Pass |
| V2-126-BB-03 | target: P2; has_active_tracks: P1; submission_types.count: P1; option_formset: P1 | `target=SPEAKER`, `has_active_tracks=True`, `submission_types.count()=2` | `QuestionOrgaForm(event=event, instance=inst)` | Giữ `is_visible_to_reviewers`, xóa `tracks` và `submission_types` | Đúng như kết quả mong đợi | Pass |
| V2-126-BB-04 | target: P3; has_active_tracks: P1; submission_types.count: P1; option_formset: P1 | `target=REVIEWER`, `has_active_tracks=True`, `submission_types.count()=2` | `QuestionOrgaForm(event=event, instance=inst)` | Xóa `is_visible_to_reviewers`, `tracks`, `submission_types`; vẫn gán `limit_teams.queryset` | Đúng như kết quả mong đợi | Pass |
