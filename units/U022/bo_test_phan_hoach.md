# U022 · `resolve_log_changes` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/log.py` (dòng 193–251)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U022_resolve_log_changes.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| activitylog.data | P1: dict có 'changes' khác rỗng | P2: None/{} → None; P3: không có/rỗng 'changes' → None | không có biên số – chỉ phân hoạch |
| activitylog.content_object | P1: tồn tại | P2: None (đã xoá) → None | không có biên số – chỉ phân hoạch |
| giá trị old/new của mỗi change | P1: ít nhất một truthy | P2: cả hai falsy → bỏ qua khóa | không có biên số – chỉ phân hoạch |
| loại khóa | P1: 'question-<pk>'; P2: khóa trong settings_form_fields; P3: 'locales'/'content_locales'; P4: có dấu '.'; P5: field FK; P6: M2M; P7: quan hệ ngược; P8: field thường; P9: không phải field (EXTRA_CHANGE_LABELS / capitalize) | P10: 'question-<không phải số>' | không có biên số – chỉ phân hoạch |
| activitylog.event (với P1) | P1: có event và câu hỏi tồn tại; P2: câu hỏi không tồn tại; P3: event None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U022-BB-01 | activitylog.data: P1; activitylog.content_object: P1; giá trị old/new của mỗi change: P1; loại khóa: P1; activitylog.event (với P1): P1 | Event có Question pk=12 question='T-shirt size'; content_object=Submission | changes={'question-12':{'old':'S','new':'M'}} | result['question-12'] có 'question'=<Question 12>, 'label'='T-shirt size', 'old'='S','new'='M' | Đúng như kết quả mong đợi | Pass |
| U022-BB-02 | activitylog.data: P1; activitylog.content_object: P1; giá trị old/new của mỗi change: P1; loại khóa: P1; activitylog.event (với P1): P2 | log.event có, không có Question pk=999 | changes={'question-999':{'old':'S','new':'M'}} | result['question-999'] chỉ là bản sao value, không có 'label'/'question' | Đúng như kết quả mong đợi | Pass |
| U022-BB-03 | activitylog.data: P1; activitylog.content_object: P1; giá trị old/new của mỗi change: P1; loại khóa: P1; activitylog.event (với P1): P3 | log.event=None | changes={'question-12':{'old':'S','new':'M'}} | Không truy vấn questions; result['question-12'] không có 'label' | Đúng như kết quả mong đợi | Pass |
| U022-BB-04 | activitylog.data: P1; activitylog.content_object: P1; giá trị old/new của mỗi change: P1; loại khóa: P2 | content_object=Event; khóa có trong settings_form_fields()[Event] (vd 'email') | changes={'email':{'old':'a@x.org','new':'b@x.org'}} | display có 'form_field' và 'label'==form_field.label | Đúng như kết quả mong đợi | Pass |
| U022-BB-05 | activitylog.data: P1; activitylog.content_object: P1; giá trị old/new của mỗi change: P1; loại khóa: P3 | content_object=Event | changes={'locales':{'old':['en'],'new':['en','de']}} | display['choices'] là dict code→tên ngôn ngữ cho mọi available_content_locales | Đúng như kết quả mong đợi | Pass |
| U022-BB-06 | activitylog.data: P1; activitylog.content_object: P1; giá trị old/new của mỗi change: P1; loại khóa: P4 | content_object=Submission | changes={'display_settings.heading_font':{'old':'','new':'Foo'}} | display['label']=='Heading font' | Đúng như kết quả mong đợi | Pass |
| U022-BB-07 | activitylog.data: P1; activitylog.content_object: P1; giá trị old/new của mỗi change: P1; loại khóa: P5 | content_object=Submission; Track 1='AI', 2='Web' | changes={'track':{'old':1,'new':2}} | label=verbose_name của track; old_display='AI', new_display='Web' | Đúng như kết quả mong đợi | Pass |
| U022-BB-08 | activitylog.data: P1; activitylog.content_object: P1; giá trị old/new của mỗi change: P1; loại khóa: P6 | content_object=Submission | changes={'tags':{'old':[1],'new':[1,2]}} | display có 'field' là ManyToManyField; old_display/new_display = kết quả resolve_many_to_many | Đúng như kết quả mong đợi | Pass |
| U022-BB-09 | activitylog.data: P1; activitylog.content_object: P1; giá trị old/new của mỗi change: P1; loại khóa: P7 | content_object=Question (quan hệ ngược options) | changes={'options':{'old':[...],'new':[...]}} | label==related_model._meta.verbose_name_plural | Đúng như kết quả mong đợi | Pass |
| U022-BB-10 | activitylog.data: P1; activitylog.content_object: P1; giá trị old/new của mỗi change: P1; loại khóa: P8 | content_object=Submission | changes={'title':{'old':'A','new':'B'}} | label==verbose_name của title; không có old_display/new_display | Đúng như kết quả mong đợi | Pass |
| U022-BB-11 | activitylog.data: P1; activitylog.content_object: P1; giá trị old/new của mỗi change: P1; loại khóa: P9 | content_object=User | changes={'user_email':{'old':'a','new':'b'}, 'foo_bar':{'old':'x','new':'y'}} | label 'Account email' cho user_email; label 'Foo_bar' cho foo_bar | Đúng như kết quả mong đợi | Pass |
| U022-BB-12 | activitylog.data: P2 | ActivityLog data=None | resolve_log_changes(log) | Trả về None | Đúng như kết quả mong đợi | Pass |
| U022-BB-13 | activitylog.data: P3 | ActivityLog data={'changes':{}} | resolve_log_changes(log) | Trả về None | Đúng như kết quả mong đợi | Pass |
| U022-BB-14 | activitylog.content_object: P2 | data có changes hợp lệ; content_object=None | resolve_log_changes(log) | Trả về None | Đúng như kết quả mong đợi | Pass |
| U022-BB-15 | giá trị old/new của mỗi change: P2 | content_object=Submission | changes={'title':{'old':'','new':None}} | Trả về {} (khóa bị bỏ qua) | Đúng như kết quả mong đợi | Pass |
| U022-BB-16 | loại khóa: P10 | log.event có; content_object=Submission | changes={'question-abc':{'old':'a','new':'b'}} | Mong đợi bỏ qua nhãn như câu hỏi không tồn tại; thực tế filter(pk='abc') ném ValueError [NGHI LỖI: pk không phải số không được xử lý] | XFAIL (NGHI LỖI: pk không phải số không được xử lý) | XFAIL |
