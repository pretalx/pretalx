# U083 · `available_submission_types_for_submitter`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/domain/submission.py`](../../../../src/pretalx/submission/domain/submission.py) dòng 685–724 |
| Độ phức tạp Radon (CC) | 12 |
| CFG | N = 15 nút, E = 19 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 19 − 15 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 3 |
| File test | [`test_U083_available_submission_types_for_submitter.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U083_available_submission_types_for_submitter.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
685  def available_submission_types_for_submitter(event, *, access_code=None, instance=None):
686      """Submission types a submitter may pick when creating or editing.
687  
688      Locks to the instance's current type once the proposal has moved past
689      SUBMITTED or the CfP is closed; otherwise filters by access code, by
690      per-type and global deadlines, and always includes the instance's
691      current type so an existing selection survives a deadline.
692  
693      Returns the types and whether the access code determined them.
694      """
695      submission_types = event.submission_types
696      if (
697          instance
698          and not instance._state.adding
699          and (instance.state != SubmissionStates.SUBMITTED or not event.cfp.is_open)
700      ):
701          return submission_types.filter(pk=instance.submission_type_id), False
702  
703      restricted_by_access_code = False
704      if access_code and access_code.submission_types.exists():
705          restricted_by_access_code = True
706          pks = set(access_code.submission_types.values_list("pk", flat=True))
707      elif access_code:
708          pks = set(
709              submission_types.filter(requires_access_code=False).values_list(
710                  "pk", flat=True
711              )
712          )
713      else:
714          queryset = submission_types.filter(requires_access_code=False)
715          _now = now()
716          if not event.cfp.deadline or event.cfp.deadline >= _now:
717              queryset = queryset.exclude(deadline__lt=_now)
718          else:
719              queryset = queryset.filter(deadline__gte=_now)
720          pks = set(queryset.values_list("pk", flat=True))
721  
722      if instance and not instance._state.adding:
723          pks |= {instance.submission_type_id}
724      return submission_types.filter(pk__in=pks), restricted_by_access_code
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L695–696: if instance and (not instance._state.adding) and (instance.…"}
  B2["L701: return submission_types.filter(pk=instance.submission_type_…"]
  B3{"L703–704: if access_code and access_code.submission_types.exists()"}
  B4["L705–706: restricted_by_access_code = T… … pks = set(access_code.submiss…"]
  B5{"L707: if access_code"}
  B6["L708: pks = set("]
  B7{"L714–716: if not event.cfp.deadline or event.cfp.deadline #gt;= _now"}
  B8["L717: queryset = queryset.exclude(deadline__lt=_now)"]
  B9["L719: queryset = queryset.filter(deadline__gte=_now)"]
  B10["L720: pks = set(queryset.values_list(#quot;pk#quot;, flat=True))"]
  B11{"L722: if instance and (not instance._state.adding)"}
  B12["L723: pks |= {instance.submission_type_id}"]
  B13["L724: return submission_types.filter(pk__in=pks), restricted_by_a…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B11
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B11
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B10
  B9 --> B10
  B10 --> B11
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B13
  B13 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L696→L701 (Đúng) | U083-WB-03 |
| 2 | L696→L703 (Sai) | U083-WB-01, U083-WB-02 |
| 3 | L704→L705 (Đúng) | U083-WB-02 |
| 4 | L704→L707 (Sai) | U083-WB-01, U083-WB-02 |
| 5 | L707→L708 (Đúng) | U083-WB-02 |
| 6 | L707→L714 (Sai) | U083-WB-01 |
| 7 | L716→L717 (Đúng) | U083-WB-01 |
| 8 | L716→L719 (Sai) | U083-WB-01 |
| 9 | L722→L723 (Đúng) | U083-WB-01 |
| 10 | L722→L724 (Sai) | U083-WB-01, U083-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U083-WB-01 | Kịch bản dựng trong test: deadlines and instance | assert ("exclude", {"deadline__lt": anchor}) in sub_types.calls; assert ("filter", {"pk__in": {3, 9}}) in sub_types.calls; assert ("filter", {"deadline__gte": anchor}) in sub_types_past.calls | L696→L703 (Sai); L704→L707 (Sai); L707→L714 (Sai); L716→L717 (Đúng); L716→L719 (Sai); L722→L723 (Đúng); L722→L724 (Sai) | Pass |
| U083-WB-02 | Kịch bản dựng trong test: access code branches | assert restricted is True; assert ("filter", {"pk__in": {10, 11}}) in sub_types.calls; assert restricted is False; … (+1 assert) | L696→L703 (Sai); L704→L705 (Đúng); L704→L707 (Sai); L707→L708 (Đúng); L722→L724 (Sai) | Pass |
| U083-WB-03 | Kịch bản dựng trong test: locked instance | assert restricted is False; assert sub_types.calls == [("filter", {"pk": 5})]; assert result is sub_types | L696→L701 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U083-WB-01: `Unit/bo_test_c2/test_U083_available_submission_types_for_submitter.py::test_available_submission_types_for_submitter_deadlines_and_instance`
- U083-WB-02: `Unit/bo_test_c2/test_U083_available_submission_types_for_submitter.py::test_available_submission_types_for_submitter_access_code_branches`
- U083-WB-03: `Unit/bo_test_c2/test_U083_available_submission_types_for_submitter.py::test_available_submission_types_for_submitter_locked_instance`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
