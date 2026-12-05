# V2-002 (U003) · `SubmissionOrgaForm.__init__` — Bộ test Giá trị biên & Cận biên mạnh (Robust BVA)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 320–417)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_002_SubmissionOrgaForm___init.py`

## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ trong thân hàm):
  1. `len(event.content_locales)` (số lượng ngôn ngữ nội dung, kiểu `int`, bước `ε = 1`, mốc biên `B = 1`, `Norm = 3` (`["en", "de", "fr"]`)).
  2. `event.submission_types.count()` (số lượng loại bài của sự kiện, kiểu `int`, bước `ε = 1`, mốc biên `B = 1`, `Norm = 3` loại bài).
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng rời rạc — giữ cố định ở **`Norm`** trong toàn bộ bộ biên): `instance = None` (bài mới), `anonymise = False`, `event.tags` rỗng, `event.has_active_tracks = False`, `present_multiple_times = False`, `duration.required = False`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ 3 điểm `{B - ε, B, B + ε} = {0, 1, 2}` cho mỗi biến có biên, kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** (mỗi test case chỉ thay đổi đúng 1 biến vào điểm biên/cận biên, tất cả các biến đầu vào còn lại giữ nguyên `Norm`).

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh (`{B - ε, B, B + ε}`)

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Boundary Condition (from Spec) | Selected Robust Boundaries (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|---|
| `event.content_locales` | `list[str]` / độ dài `int` (`ε = 1`) | `["en", "de", "fr"]` (`len = 3`) | `len == 1` xóa field `content_locale`; khác `1` giữ field & gán `choices` | **Cận biên dưới**: `0` (`[]`); **Biên**: `1` (`["en"]`); **Cận biên trên**: `2` (`["en", "de"]`) | Xét biên mạnh (OFAT) |
| `event.submission_types` | `QuerySet` / số lượng `int` (`ε = 1`) | `3` loại bài | `count > 1` (và `duration` không bắt buộc) thêm `duration_help`; `count ≤ 1` không thêm | **Cận biên dưới**: `0` loại; **Biên**: `1` loại; **Cận biên trên**: `2` loại | Xét biên mạnh (OFAT) |
| `anonymise` | `bool` (không có `ε`) | `False` | Không có biên số – chỉ phân hoạch | — | Giữ cố định `Norm` |
| `instance` | `Submission \| None` | `None` (bài mới) | Không có biên số – chỉ phân hoạch | — | Giữ cố định `Norm` |
| `event.tags`, `event.has_active_tracks`, `present_multiple_times` | `bool` / tập cấu hình | Tắt / rỗng | Không có biên số – chỉ phân hoạch | — | Giữ cố định `Norm` |

## 2. Bảng Test Case Biên & Cận biên mạnh (OFAT với Norm)

| Test Case ID | Variable Under Test | Technique | Boundary (`B ± ε`) | Precondition (Other Vars = Norm) | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|---|
| V2-002-BB-12 | `event.content_locales` | Cận biên | `len = 0` (`B - 1`, ngoài miền hợp lệ) | `submission_types=3 (Norm)`, `anonymise=False`, `instance=None` | `SubmissionOrgaForm(event)` với `content_locales=[]` | Giữ field `content_locale` với `choices=[]` | Đúng như kết quả mong đợi | Pass |
| U003-BB-08 | `event.content_locales` | Biên | `len = 1` (`B`) | `submission_types=3 (Norm)`, `anonymise=False`, `instance=None` | `SubmissionOrgaForm(event)` với `content_locales=['en']` | Không có field `'content_locale'` | Đúng như kết quả mong đợi | Pass |
| U003-BB-10 | `event.content_locales` | Cận biên | `len = 2` (`B + 1`) | `submission_types=3 (Norm)`, `anonymise=False`, `instance=None` | `SubmissionOrgaForm(event)` với `content_locales=['en','de']` | Có field `'content_locale'`, `choices = named_content_locales` | Đúng như kết quả mong đợi | Pass |
| V2-002-BB-13 | `event.submission_types` | Cận biên | `count = 0` (`B - 1`, ngoài miền hợp lệ) | `content_locales=['en','de','fr'] (Norm)`, `duration` không bắt buộc, `anonymise=False`, `instance=None` | `SubmissionOrgaForm(event)` với `0` submission_type (stub rỗng) | `help_text` của `duration` không thêm `duration_help` | Đúng như kết quả mong đợi | Pass |
| U003-BB-09 | `event.submission_types` | Biên | `count = 1` (`B`) | `content_locales=['en','de','fr'] (Norm)`, `duration` không bắt buộc, `anonymise=False`, `instance=None` | `SubmissionOrgaForm(event)` với `1` submission_type | `help_text` của `duration` không thêm `duration_help` | Đúng như kết quả mong đợi | Pass |
| U003-BB-11 | `event.submission_types` | Cận biên | `count = 2` (`B + 1`) | `content_locales=['en','de','fr'] (Norm)`, `duration` không bắt buộc, `anonymise=False`, `instance=None` | `SubmissionOrgaForm(event)` với `2` submission_type | `help_text` của `duration` có thêm `duration_help` | Đúng như kết quả mong đợi | Pass |
