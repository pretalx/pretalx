# U127 · `SubmissionViewSet.get_queryset`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/views/submission.py`](../../../../src/pretalx/api/views/submission.py) dòng 258–295 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 14 nút, E = 19 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (= E − N + 2 = 19 − 14 + 2) |
| Nhánh C2 | 12/12 |
| Số test case | 4 |
| File test | [`test_U127_SubmissionViewSet_get_queryset.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U127_SubmissionViewSet_get_queryset.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
258      def get_queryset(self):
259          if not self.event:
260              # This is just during api doc creation
261              return self.queryset
262  
263          speakers_expanded = self.expands_path("speakers")
264          prefetches = [
265              sorted_speakers_prefetch(),
266              Prefetch("answers", queryset=Answer.objects.select_related("question")),
267              current_slots_prefetch(self.event),
268              "tags",
269              "resources",
270          ]
271          if speakers_expanded:
272              prefetches.append(
273                  Prefetch(
274                      "speakers__answers",
275                      queryset=Answer.objects.select_related("question"),
276                  )
277              )
278              if self.can_change_submissions and self.event.cfp.request_availabilities:
279                  prefetches.append("speakers__availabilities")
280          if self.can_change_submissions:
281              prefetches += ["reviews", "assigned_reviewers", "invitations"]
282          queryset = (
283              submissions_for_user(self.event, self.request.user)
284              .prefetch_related(*prefetches)
285              .order_by("code")
286          )
287          expand_prefetches = self.answer_prefetches("answers")
288          expand_prefetches += self.answer_prefetches("speakers.answers")
289          if expand_prefetches:
290              queryset = queryset.prefetch_related(*expand_prefetches)
291          if self.event.get_feature_flag("attendee_signup"):
292              queryset = annotate_submission_signup_status(
293                  queryset, self.event.current_schedule
294              )
295          return queryset
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L259: if not self.event"}
  B2["L261: return self.queryset"]
  B3{"L263–271: if speakers_expanded"}
  B4{"L272–278: if self.can_change_submissions and self.event.cfp.request_a…"}
  B5["L279: prefetches.append(#quot;speakers__availabilities#quot;)"]
  B6{"L280: if self.can_change_submissions"}
  B7["L281: prefetches += [#quot;reviews#quot;, #quot;assigned_reviewers#quot;, #quot;invitation…"]
  B8{"L282–289: if expand_prefetches"}
  B9["L290: queryset = queryset.prefetch_related(*expand_prefetches)"]
  B10{"L291: if self.event.get_feature_flag('attendee_signup')"}
  B11["L292: queryset = annotate_submission_signup_status("]
  B12["L295: return queryset"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B6
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> B6
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B8
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B10
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> B12
  B12 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L259→L261 (Đúng) | U127-WB-03 |
| 2 | L259→L263 (Sai) | U127-WB-04, U127-WB-02, U127-WB-01 |
| 3 | L271→L272 (Đúng) | U127-WB-04, U127-WB-01 |
| 4 | L271→L280 (Sai) | U127-WB-02 |
| 5 | L278→L279 (Đúng) | U127-WB-01 |
| 6 | L278→L280 (Sai) | U127-WB-04 |
| 7 | L280→L281 (Đúng) | U127-WB-04, U127-WB-01 |
| 8 | L280→L282 (Sai) | U127-WB-02 |
| 9 | L289→L290 (Đúng) | U127-WB-01 |
| 10 | L289→L291 (Sai) | U127-WB-04, U127-WB-02 |
| 11 | L291→L292 (Đúng) | U127-WB-01 |
| 12 | L291→L295 (Sai) | U127-WB-04, U127-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U127-WB-01 | Kịch bản dựng trong test: submission get queryset all expansions and signup annotation | assert result is annotated_qs; assert annotate_calls == [(query, current_schedule)]; assert "speakers__availabilities" in base_prefetches; … (+4 assert) | L259→L263 (Sai); L271→L272 (Đúng); L278→L279 (Đúng); L280→L281 (Đúng); L289→L290 (Đúng); L291→L292 (Đúng) | Pass |
| U127-WB-02 | Kịch bản dựng trong test: submission get queryset minimal | assert result is query; assert query.order_by_args == ("code",); assert query.prefetch_related_calls == [ ( "sorted-speakers", ("Prefetch", "answers", "answer-qs"), "current-slots", "tags", "resources", ) ] | L259→L263 (Sai); L271→L280 (Sai); L280→L282 (Sai); L289→L291 (Sai); L291→L295 (Sai) | Pass |
| U127-WB-03 | Kịch bản dựng trong test: submission get queryset returns default without event | assert view.get_queryset() is sentinel_qs | L259→L261 (Đúng) | Pass |
| U127-WB-04 | Kịch bản dựng trong test: submission get queryset speakers expanded without availabilities | assert ("Prefetch", "speakers__answers", "answer-qs") in base_prefetches; assert "speakers__availabilities" not in base_prefetches | L259→L263 (Sai); L271→L272 (Đúng); L278→L280 (Sai); L280→L281 (Đúng); L289→L291 (Sai); L291→L295 (Sai) | Pass |

Test tương ứng (pytest node id):

- U127-WB-01: `Unit/bo_test_c2/test_U127_SubmissionViewSet_get_queryset.py::test_submission_get_queryset_all_expansions_and_signup_annotation`
- U127-WB-02: `Unit/bo_test_c2/test_U127_SubmissionViewSet_get_queryset.py::test_submission_get_queryset_minimal`
- U127-WB-03: `Unit/bo_test_c2/test_U127_SubmissionViewSet_get_queryset.py::test_submission_get_queryset_returns_default_without_event`
- U127-WB-04: `Unit/bo_test_c2/test_U127_SubmissionViewSet_get_queryset.py::test_submission_get_queryset_speakers_expanded_without_availabilities`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
