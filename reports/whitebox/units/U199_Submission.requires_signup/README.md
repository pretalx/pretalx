# U199 · `Submission.requires_signup`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/models/submission.py`](../../../../src/pretalx/submission/models/submission.py) dòng 684–694 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 9 nút, E = 11 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 11 − 9 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 4 |
| File test | [`test_submission_models_submission_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_models_submission_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
683      @cached_property
684      def requires_signup(self) -> bool:
685          annotated = getattr(self, "_annotated_requires_signup", None)
686          if annotated is not None:
687              return annotated
688          if self.attendee_signup_required is not None:
689              return self.attendee_signup_required
690          track_requires = bool(self.track_id and self.track.attendee_signup_required)
691          if not self.submission_type_id:
692              # Unsaved instance may not have a submission type yet
693              return track_requires
694          return track_requires or self.submission_type.attendee_signup_required
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L685–686: if annotated is not None"}
  B2["L687: return annotated"]
  B3{"L688: if self.attendee_signup_required is not None"}
  B4["L689: return self.attendee_signup_required"]
  B5{"L690–691: if not self.submission_type_id"}
  B6["L693: return track_requires"]
  B7["L694: return track_requires or self.submission_type.attendee_sign…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L686→L687 (Đúng) | U199-WB-04 |
| 2 | L686→L688 (Sai) | U199-WB-02, U199-WB-03, U199-WB-01 |
| 3 | L688→L689 (Đúng) | U199-WB-02 |
| 4 | L688→L690 (Sai) | U199-WB-03, U199-WB-01 |
| 5 | L691→L693 (Đúng) | U199-WB-03 |
| 6 | L691→L694 (Sai) | U199-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U199-WB-01 | annotated=None; attendee_signup_required=None; track_id=1; track_requires=False; submission_type_id=2; type_requires=False | expected=False ¦ assert Submission.requires_signup.func(sub) is expected | L686→L688 (Sai); L688→L690 (Sai); L691→L694 (Sai) | Pass |
| U199-WB-02 | annotated=None; attendee_signup_required=False; track_id=1; track_requires=True; submission_type_id=1; type_requires=True | expected=False ¦ assert Submission.requires_signup.func(sub) is expected | L686→L688 (Sai); L688→L689 (Đúng) | Pass |
| U199-WB-03 | annotated=None; attendee_signup_required=None; track_id=1; track_requires=True; submission_type_id=None; type_requires=False | expected=True ¦ assert Submission.requires_signup.func(sub) is expected | L686→L688 (Sai); L688→L690 (Sai); L691→L693 (Đúng) | Pass |
| U199-WB-04 | annotated=True; attendee_signup_required=False; track_id=None; track_requires=False; submission_type_id=None; type_requires=False | expected=True ¦ assert Submission.requires_signup.func(sub) is expected | L686→L687 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U199-WB-01: `Unit/whitebox/test_submission_models_submission_units.py::test_submission_requires_signup_branches[None-None-1-False-2-False-False]`
- U199-WB-02: `Unit/whitebox/test_submission_models_submission_units.py::test_submission_requires_signup_branches[None-False-1-True-1-True-False]`
- U199-WB-03: `Unit/whitebox/test_submission_models_submission_units.py::test_submission_requires_signup_branches[None-None-1-True-None-False-True]`
- U199-WB-04: `Unit/whitebox/test_submission_models_submission_units.py::test_submission_requires_signup_branches[True-False-None-False-None-False-True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
