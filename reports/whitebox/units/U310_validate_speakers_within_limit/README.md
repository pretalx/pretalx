# U310 · `validate_speakers_within_limit`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/validators/speaker.py`](../../../../src/pretalx/submission/validators/speaker.py) dòng 11–35 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 6 nút, E = 7 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 7 − 6 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 2 |
| File test | [`test_U310_validate_speakers_within_limit.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U310_validate_speakers_within_limit.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
11  def validate_speakers_within_limit(event, *, current, pending, additional):
12      """Raise if adding more speakers would exceed the per-proposal limit.
13  
14      ``current`` is the number of speakers already on the proposal (count
15      1 for an unsaved proposal where the submitter is the first speaker),
16      ``pending`` the number of unaccepted invitations, and ``additional``
17      the number of new speakers about to be added or invited.
18  
19      Deliberately not wired into ``Submission.clean()``: the limit gates
20      the *act of adding* a speaker, not the proposal's persistent state.
21      Once speakers are on a proposal, blocking unrelated edits because
22      ``current > max_speakers`` (e.g. an organiser lowered the limit, or
23      a reviewer is updating a different field) would be hostile, and a
24      validation error cannot force a speaker removal.
25      """
26      max_speakers = event.cfp.max_speakers
27      if max_speakers is None:
28          max_speakers = DEFAULT_MAX_SPEAKERS
29      if current + pending + additional > max_speakers:
30          raise ValidationError(
31              _(
32                  "This would exceed the maximum of {max} speakers per proposal. "
33                  "Currently: {current} speaker(s) and {pending} pending invitation(s)."
34              ).format(max=max_speakers, current=current, pending=pending)
35          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L26–27: if max_speakers is None"}
  B2["L28: max_speakers = DEFAULT_MAX_SPEAKERS"]
  B3{"L29: if current + pending + additional #gt; max_speakers"}
  B4["L30: raise ValidationError("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> EXIT
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L27→L28 (Đúng) | U310-WB-02 |
| 2 | L27→L29 (Sai) | U310-WB-01 |
| 3 | L29→L30 (Đúng) | U310-WB-02 |
| 4 | L29→thoát hàm (Sai) | U310-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U310-WB-01 | max_speakers=3; current=1; pending=1; additional=1 | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L27→L29 (Sai); L29→thoát hàm (Sai) | Pass |
| U310-WB-02 | max_speakers=None; current=50; pending=0; additional=1 | assert "maximum of" in str(exc_info.value); ném ValidationError | L27→L28 (Đúng); L29→L30 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U310-WB-01: `Unit/bo_test_c2/test_U310_validate_speakers_within_limit.py::test_validate_speakers_within_limit_allows_within_bound[3-1-1-1]`
- U310-WB-02: `Unit/bo_test_c2/test_U310_validate_speakers_within_limit.py::test_validate_speakers_within_limit_raises_when_exceeded[None-50-0-1]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
