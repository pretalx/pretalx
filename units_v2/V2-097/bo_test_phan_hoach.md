# V2-097 · `AccessCodeSendForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/access_code.py` (dòng 58–116)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_097_AccessCodeSendForm___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `instance.tracks.all()` | P1: rỗng (`[]`); P2: không rỗng (≥1 track) | — | số lượng track: `0` (Biên), `1` (Cận biên), `2` (Cận biên) |
| `instance.submission_types.all()` | P1: rỗng (`[]`); P2: không rỗng (≥1 loại bài) | — | số lượng loại bài: `0` (Biên), `1` (Cận biên), `2` (Cận biên) |
| `instance.valid_until` | P1: `None` (không ghi hạn); P2: đối tượng `datetime` (ghi hạn `YYYY-MM-DD HH:MM`) | — | không có biên số so sánh – tồn tại/rỗng |
| `kwargs["initial"]` | P1: không truyền (`{}`); P2: truyền sẵn dict có khóa khác (giữ nguyên khóa cũ + thêm `subject`, `text`) | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-097-BB-01 | `tracks`: P1; `submission_types`: P1; `valid_until`: P1 (`None`); `initial`: P1 | Stub `get_mail_context`, `truncate_subject`, `format_map`, `forms.Form.__init__` | `tracks=[]`, `submission_types=[]`, `valid_until=None` | `initial["text"]` chứa câu chung `"submit a proposal to our CfP."`, không chứa câu track/type/valid_until | Đúng như kết quả mong đợi | Pass |
| V2-097-BB-02 | `tracks`: P2; `submission_types`: P1; `valid_until`: P1 | Stub phụ thuộc | `tracks=[Track("Security")]`, `submission_types=[]`, `valid_until=None` | `initial["text"]` chứa `"track(s): Security."`, không chứa câu chung và không chứa câu session type | Đúng như kết quả mong đợi | Pass |
| V2-097-BB-03 | `tracks`: P1; `submission_types`: P2; `valid_until`: P2 | Stub phụ thuộc | `tracks=[]`, `submission_types=[Type("Talk")]`, `valid_until=2026-06-15 14:30:00` | `initial["text"]` chứa `"session type(s): Talk."` và `"valid until 2026-06-15 14:30."`, không chứa câu chung | Đúng như kết quả mong đợi | Pass |
| V2-097-BB-04 | `tracks`: P2; `submission_types`: P2; `valid_until`: P2; `initial`: P2 | `initial={"to": "user@example.com"}` | `tracks=[T1, T2]`, `submission_types=[S1, S2]`, `valid_until=2026-12-31 23:59:00`, `initial={"to": "user@example.com"}` | `initial` giữ nguyên `"to"`, chứa cả danh sách tracks (`"T1, T2"`), session types (`"S1, S2"`), `"valid until 2026-12-31 23:59."`, không chứa câu chung | Đúng như kết quả mong đợi | Pass |
