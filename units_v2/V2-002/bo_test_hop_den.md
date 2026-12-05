# Bộ kiểm thử Hộp đen hợp nhất — V2-002 (`SubmissionOrgaForm.__init__`)

- **File nguồn:** `src/pretalx/submission/interfaces/forms/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_002_SubmissionOrgaForm___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `event.content_locales` — Kiểu/bước: `list[str] / int (ε = 1)`, `nom`: `['en', 'de', 'fr'] (len = 3)`, Biên & cận biên: 0 ([]), 1 (['en']), 2 (['en', 'de']).
  - `event.submission_types` (khi `duration.required = False`) — Kiểu/bước: `QuerySet / int (ε = 1)`, `nom`: `3 loại bài`, Biên & cận biên: 0 loại, 1 loại, 2 loại.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `instance`, `slot wip của instance (start not null)`, `anonymise`, `instance.anonymised (khi anonymise=True)`, `event.tags`, `feature flag present_multiple_times`, `event.has_active_tracks`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event.content_locales` | list[str] / int (ε = 1) | ['en', 'de', 'fr'] (len = 3) | P1: len = 1; P2: len >= 2 | len = 0 (ngoài miền chuẩn) | 0 ([]), 1 (['en']), 2 (['en', 'de']) |
| `event.submission_types` (với `duration.required`) | QuerySet / int (ε = 1) | 3 loại bài (duration không required) | P1: 1 type; P2: >=2 type và duration không required | 0 type (ngoài miền chuẩn) | 0 loại, 1 loại, 2 loại |
| `instance` | Submission \| None (phân hoạch) | None (bài mới) | P1: None/đang adding; P2: đã lưu, state accepted/confirmed; P3: đã lưu, state khác | - | Không có biên số – chỉ phân hoạch |
| `slot wip của instance (start not null)` | object / bool (phân hoạch) | không có slot | P1: có; P2: không | - | Không có biên số – chỉ phân hoạch |
| `anonymise` | bool (không có cận biên) | False | P1: False; P2: True | - | Không có biên số – chỉ phân hoạch |
| `instance.anonymised` (khi `anonymise=True`) | dict \| None (phân hoạch) | None | P1: có dữ liệu; P2: None/{} | - | Không có biên số – chỉ phân hoạch |
| `event.tags` | QuerySet (phân hoạch) | rỗng | P1: có; P2: không | - | Không có biên số – chỉ phân hoạch |
| `feature flag present_multiple_times` | bool (không có cận biên) | False (tắt) | P1: bật; P2: tắt | - | Không có biên số – chỉ phân hoạch |
| `event.has_active_tracks` | bool (không có cận biên) | False (tắt) | P1: True; P2: False | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (13 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U003-BB-01` | Phân hoạch | instance: P1; anonymise: P1; event.tags: P2; present_multiple_times: P2; has_active_tracks: P2; content_locales: P1; submission_types: P2 | event có 2 type, duration không required, không tag, không track active, 1 content locale, flag present_multiple_times tắt | SubmissionOrgaForm(event) | Có field 'state' (không có choice 'draft', initial='submitted'); có room/start/end; không có tags, track, content_locale, slot_count; help_text duration có thêm duration_help | Đúng như kết quả mong đợi | **Pass** |
| `U003-BB-02` | Phân hoạch | instance: P2; slot wip: P1; event.tags: P1; present_multiple_times: P1; has_active_tracks: P1; content_locales: P2; submission_types: P1 | instance accepted có slot wip room R1 start 10:00 end 10:30; event có tag T1, track active T1, content_locales ['en','de'], 1 type, flag present_multiple_times bật | SubmissionOrgaForm(event, instance=inst) | Không có 'state'; room.initial=R1, start/end initial = local_start/local_end; tags queryset={T1} required=False; có 'slot_count'; track queryset={T1}; content_locale.choices = named_content_locales; help_text duration không thêm duration_help | Đúng như kết quả mong đợi | **Pass** |
| `U003-BB-03` | Phân hoạch | instance: P2; slot wip: P2 | instance confirmed không slot | Form(event, instance=inst) | Có room/start/end với initial=None | Đúng như kết quả mong đợi | **Pass** |
| `U003-BB-04` | Phân hoạch | instance: P3 | instance submitted | Form(event, instance=inst) | Không có 'state', không có room/start/end | Đúng như kết quả mong đợi | **Pass** |
| `U003-BB-05` | Phân hoạch | anonymise: P2; instance.anonymised: P1 | inst title='Real', anonymised={'title':'Anon'} | Form(event, instance=inst, anonymise=True) | initial['title']='Anon'; các field khác lấy từ instance; form.instance là instance mới (không bind instance cũ); không có 'state' | Đúng như kết quả mong đợi | **Pass** |
| `U003-BB-06` | Phân hoạch | anonymise: P2; instance.anonymised: P2 | inst title='Real', anonymised=None | Form(event, instance=inst, anonymise=True) | initial['title']='Real' | Đúng như kết quả mong đợi | **Pass** |
| `U003-BB-07` | Phân hoạch | instance: P1; anonymise: P2 | - | Form(event, anonymise=True) không instance | Mong đợi: lỗi rõ ràng hoặc form rỗng; thực tế AttributeError 'NoneType' object has no attribute 'anonymised' [NGHI LỖI: anonymise=True không kiểm tra instance None] | XFAIL (NGHI LỖI: anonymise=True không kiểm tra instance None (AttributeError)) | **XFAIL** |
| `V2-002-BB-12` | Cận biên | event.content_locales: len = 0 (B - 1, ngoài miền hợp lệ) | submission_types=3 (Norm), anonymise=False, instance=None | SubmissionOrgaForm(event) với content_locales=[] | Giữ field content_locale với choices=[] | Đúng như kết quả mong đợi | **Pass** |
| `U003-BB-08` | Biên | event.content_locales: len = 1 (B) | submission_types=3 (Norm), anonymise=False, instance=None | SubmissionOrgaForm(event) với content_locales=['en'] | Không có field 'content_locale' | Đúng như kết quả mong đợi | **Pass** |
| `U003-BB-10` | Cận biên | event.content_locales: len = 2 (B + 1) | submission_types=3 (Norm), anonymise=False, instance=None | SubmissionOrgaForm(event) với content_locales=['en','de'] | Có field 'content_locale', choices = named_content_locales | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-13` | Cận biên | event.submission_types: count = 0 (B - 1, ngoài miền hợp lệ) | content_locales=['en','de','fr'] (Norm), duration không bắt buộc, anonymise=False, instance=None | SubmissionOrgaForm(event) với 0 submission_type (stub rỗng) | help_text của duration không thêm duration_help | Đúng như kết quả mong đợi | **Pass** |
| `U003-BB-09` | Biên | event.submission_types: count = 1 (B) | content_locales=['en','de','fr'] (Norm), duration không bắt buộc, anonymise=False, instance=None | SubmissionOrgaForm(event) với 1 submission_type | help_text của duration không thêm duration_help | Đúng như kết quả mong đợi | **Pass** |
| `U003-BB-11` | Cận biên | event.submission_types: count = 2 (B + 1) | content_locales=['en','de','fr'] (Norm), duration không bắt buộc, anonymise=False, instance=None | SubmissionOrgaForm(event) với 2 submission_type | help_text của duration có thêm duration_help | Đúng như kết quả mong đợi | **Pass** |
