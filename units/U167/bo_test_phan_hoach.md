# U167 · `AddSpeakerForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 96–133)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U167_AddSpeakerForm___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| standalone | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| len(event.named_locales) | P1: >=2 -> giữ field locale | P2: None/[] hoặc 1 ngôn ngữ -> bỏ field locale | 0, 1 (min-1), 2 (min), 3 (min+1) |
| is_bound | P1: unbound -> điền initial invite_subject/text; P2: bound -> không điền | - | không có biên số – chỉ phân hoạch |
| event.locale có trong invite_template_variants | P1: có -> dùng bản đã render; P2: không có -> _render_invite(event.locale) | - | không có biên số – chỉ phân hoạch |
| event | P1: Event hợp lệ | P2: None | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U167-BB-01 | standalone: P2; len(event.named_locales): P1; is_bound: P1; event.locale có trong invite_template_variants: P1; event: P1 | event demo named_locales=[('en','English'),('de','Deutsch')], locale='en'; template NEW_SPEAKER_INVITE subject '{event_name} invite' (có biến thể 'en') | AddSpeakerForm(event=demo) | invite_role==NEW_SPEAKER_INVITE; fields['speaker'].widget.remote_url==event.orga_urls.speaker_search; fields['locale'].choices==named_locales, initial=='en'; invite_subject.initial=='Demo invite'; widget speaker không có attrs 'data-existing-selectable'; created_profile False | Đúng như kết quả mong đợi | Pass |
| U167-BB-02 | standalone: P1; event.locale có trong invite_template_variants: P2 | named_locales=[('en',..),('de',..)], event.locale='fr' (không có trong invite_template_variants) | AddSpeakerForm(event=demo, standalone=True) | speaker widget attrs['data-existing-selectable']=='false', attrs['data-existing-note']=='This speaker already exists.'; send_invite.initial True; invite_role==STANDALONE_SPEAKER_INVITE; initial subject/text lấy từ _render_invite('fr') (fallback), không KeyError | Đúng như kết quả mong đợi | Pass |
| U167-BB-03 | is_bound: P2 | event demo | AddSpeakerForm(event=demo, data={'speaker':'a@x.org'}) | invite_subject.initial và invite_text.initial giữ giá trị mặc định của field (không render template) | Đúng như kết quả mong đợi | Pass |
| U167-BB-04 | len(event.named_locales): P2 | event.named_locales=[] | AddSpeakerForm(event=demo) | 'locale' không có trong form.fields, không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U167-BB-05 | event: P2 | - | AddSpeakerForm(event=None) | Ném AttributeError khi truy cập event.orga_urls [NGHI LỖI: event mặc định None nhưng bắt buộc] | Đúng như kết quả mong đợi | Pass |
