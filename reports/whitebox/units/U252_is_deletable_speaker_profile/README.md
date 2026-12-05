# U252 · `is_deletable_speaker_profile`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/rules.py`](../../../../src/pretalx/person/rules.py) dòng 45–55 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 10 nút, E = 11 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (đồ thị có P = 2 thành phần rời: E − N + 2P = 5) |
| Nhánh C2 | 6/6 |
| Số test case | 4 |
| File test | [`test_U252_is_deletable_speaker_profile.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U252_is_deletable_speaker_profile.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
44  @rules.predicate
45  def is_deletable_speaker_profile(user, obj):
46      from pretalx.person.models import SpeakerProfile  # noqa: PLC0415 -- predicate
47  
48      if not isinstance(obj, SpeakerProfile):
49          return False
50      if not obj.is_managed:
51          return False
52      submission_count = getattr(obj, "submission_count", None)
53      if submission_count is not None:
54          return submission_count == 0
55      return not obj.submissions.exists()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L46: from pretalx.person.models import SpeakerProfile # noqa: PL…"]
  B2{"L48: if not isinstance(obj, SpeakerProfile)"}
  B3["L49: return False"]
  B4{"L50: if not obj.is_managed"}
  B5["L51: return False"]
  B6{"L52–53: if submission_count is not None"}
  B7["L54: return submission_count == 0"]
  B8["L55: return not obj.submissions.exists()"]
  EXIT(["Kết thúc"])
  START --> B1
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> EXIT
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> EXIT
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> EXIT
  B8 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L48→L49 (Đúng) | U252-WB-02 |
| 2 | L48→L50 (Sai) | U252-WB-04, U252-WB-01, U252-WB-03 |
| 3 | L50→L51 (Đúng) | U252-WB-03 |
| 4 | L50→L52 (Sai) | U252-WB-04, U252-WB-01 |
| 5 | L53→L54 (Đúng) | U252-WB-04 |
| 6 | L53→L55 (Sai) | U252-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U252-WB-01 | has_submissions=False | expected=True ¦ assert rules.is_deletable_speaker_profile(None, profile) is expected | L48→L50 (Sai); L50→L52 (Sai); L53→L55 (Sai) | Pass |
| U252-WB-02 | Kịch bản dựng trong test: rejects non speaker profile | assert rules.is_deletable_speaker_profile(None, SimpleNamespace()) is False | L48→L49 (Đúng) | Pass |
| U252-WB-03 | Kịch bản dựng trong test: rejects unmanaged profile | assert rules.is_deletable_speaker_profile(None, profile) is False | L48→L50 (Sai); L50→L51 (Đúng) | Pass |
| U252-WB-04 | submission_count=0 | expected=True ¦ assert rules.is_deletable_speaker_profile(None, profile) is expected | L48→L50 (Sai); L50→L52 (Sai); L53→L54 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U252-WB-01: `Unit/bo_test_c2/test_U252_is_deletable_speaker_profile.py::test_is_deletable_speaker_profile_falls_back_to_submissions_exists[False-True]`
- U252-WB-02: `Unit/bo_test_c2/test_U252_is_deletable_speaker_profile.py::test_is_deletable_speaker_profile_rejects_non_speaker_profile`
- U252-WB-03: `Unit/bo_test_c2/test_U252_is_deletable_speaker_profile.py::test_is_deletable_speaker_profile_rejects_unmanaged_profile`
- U252-WB-04: `Unit/bo_test_c2/test_U252_is_deletable_speaker_profile.py::test_is_deletable_speaker_profile_uses_annotated_submission_count[0-True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
