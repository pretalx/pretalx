# U006 · `ReviewTable.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 606–709)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U006_ReviewTable___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self, can_see_all_reviews, is_reviewer, can_view_speakers, can_accept_submissions, independent_categories, aggregate_method, request_user] → event / user (has_user) | P1: event + user đã lưu -> has_user True | P2: event None; P3: user None; P4: user.pk None -> has_user False | không có biên số – chỉ phân hoạch |
| aggregate_method | P1: None -> event.review_settings['aggregate_method'] (hoặc 'mean' nếu không có event); P2: 'median'; P3: 'mean' | P4: giá trị khác ('foo') -> xử lý như mean | không có biên số – chỉ phân hoạch |
| can_see_all_reviews | P1: None -> get_can_see_all_reviews; P2: True; P3: False | - | không có biên số – chỉ phân hoạch |
| is_reviewer | P1: None -> có quyền submission.create_review HOẶC đã có Review trong event; P2: True; P3: False | - | không có biên số – chỉ phân hoạch |
| can_view_speakers | P1: None -> quyền person.reviewer_list_speakerprofile; P2: True; P3: False | - | không có biên số – chỉ phân hoạch |
| can_accept_submissions | P1: None -> quyền accept_or_reject và tồn tại submission SUBMITTED; P2: True; P3: False | - | số submission SUBMITTED: 0, 1 |
| independent_categories | P1: None -> category is_independent=True & active=True của event; P2: list truyền vào | - | số category: 0, 1, 2 |
| tags / for_export / filterset | P1: không export, filter tags chưa đặt -> exclude 'tags'; P2: for_export True; P3: filterset.is_set('tags') | - | không có biên số – chỉ phân hoạch |
| request_user | P1: None -> = user; P2: user khác truyền vào | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U006-BB-01 | event / user (has_user): P1; aggregate_method: P2; can_see_all_reviews: P2; is_reviewer: P2; can_view_speakers: P2; can_accept_submissions: P2; independent_categories: P2; tags / for_export / filterset: P1; request_user: P1 | event demo, user orga đã lưu; category độc lập c1 | ReviewTable(data=qs, event=demo, user=orga, aggregate_method='median', can_see_all_reviews=True, is_reviewer=True, can_view_speakers=True, can_accept_submissions=True, independent_categories=[c1]) (for_export False, không filter tags, request_user=None) | 'mean_score' trong exclude, 'median_score' không; 'user_score','speakers' không bị exclude; có cột 'independent_score_<c1.pk>' verbose_name=c1.name; có cột 'actions' (TemplateColumn 'orga/tables/columns/review_actions.html', orderable False, exclude_from_export True); 'tags' trong exclude; self.request_user is orga | Đúng như kết quả mong đợi | Pass |
| U006-BB-02 | aggregate_method: P3; can_see_all_reviews: P1; is_reviewer: P3; can_view_speakers: P3; can_accept_submissions: P3; independent_categories: P1; tags / for_export / filterset: P2; request_user: P2 | user u có quyền submission.list_all_review; event có c1 (independent, active), c2 (independent, inactive), c3 (không independent); user r khác | ReviewTable(data=qs, event=demo, user=u, aggregate_method='mean', can_see_all_reviews=None, is_reviewer=False, can_view_speakers=False, can_accept_submissions=False, independent_categories=None, for_export=True, request_user=r) | can_see_all_reviews True; 'median_score' trong exclude, 'mean_score' không; 'user_score' và 'speakers' trong exclude; không có cột 'actions'; self.independent_categories==[c1] (1 cột độc lập); 'tags' không bị exclude; self.request_user is r | Đúng như kết quả mong đợi | Pass |
| U006-BB-03 | aggregate_method: P1; can_see_all_reviews: P3; is_reviewer: P1; can_view_speakers: P1; can_accept_submissions: P1; tags / for_export / filterset: P3 | event.review_settings['aggregate_method']='median'; user u: has_perm create_review False, reviewer_list_speakerprofile True, accept_or_reject_submission True; u đã có 1 Review trong event; event có 1 submission SUBMITTED; filterset.is_set('tags') True | ReviewTable(data=qs, event=demo, user=u, can_see_all_reviews=False, filterset=fs) (các cờ khác None) | self.aggregate_method=='median'; cả 'median_score' và 'mean_score' trong exclude; is_reviewer True ('user_score' không bị exclude); can_view_speakers True ('speakers' không bị exclude); can_accept_submissions True (có cột 'actions'); 'tags' không bị exclude | Đúng như kết quả mong đợi | Pass |
| U006-BB-04 | event / user (has_user): P2 | - | ReviewTable(data=qs, event=None, user=orga) (mọi cờ None) | aggregate_method=='mean'; can_see_all_reviews False; is_reviewer False; can_view_speakers False; can_accept_submissions False; independent_categories==[] | Đúng như kết quả mong đợi | Pass |
| U006-BB-05 | event / user (has_user): P3 | event demo có category c1 độc lập active | ReviewTable(data=qs, event=demo, user=None) (mọi cờ None) | has_user False -> can_see_all_reviews, is_reviewer, can_view_speakers, can_accept_submissions đều False; request_user None; independent_categories==[c1] | Đúng như kết quả mong đợi | Pass |
| U006-BB-06 | event / user (has_user): P4 | User() chưa lưu | ReviewTable(data=qs, event=demo, user=User()) | has_user False -> is_reviewer, can_view_speakers, can_accept_submissions đều False; không gọi has_perm | Đúng như kết quả mong đợi | Pass |
| U006-BB-07 | aggregate_method: P4 | event demo | ReviewTable(data=qs, event=demo, user=orga, aggregate_method='foo', can_see_all_reviews=True) | Xử lý như mean: 'median_score' bị exclude; self.aggregate_method=='foo' | Đúng như kết quả mong đợi | Pass |
