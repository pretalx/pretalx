# U003 · `SubmissionOrgaForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 320–417)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U003_SubmissionOrgaForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `số event.content_locales`, `số submission_types & duration.required`, `Input [self, event, anonymise] → instance`, `Input [self, event, anonymise] → slot wip của instance (start not null)`, `anonymise`, `Input [self, event, anonymise] → instance.anonymised (khi anonymise)`, `event.tags tồn tại`, `feature flag present_multiple_times`, `event.has_active_tracks`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`số event.content_locales`, `số submission_types & duration.required`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self, event, anonymise] → instance | P1: None/đang adding; P2: đã lưu, state accepted/confirmed; P3: đã lưu, state khác | - | không có biên số – chỉ phân hoạch |
| Input [self, event, anonymise] → slot wip của instance (start not null) | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| anonymise | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| Input [self, event, anonymise] → instance.anonymised (khi anonymise) | P1: có dữ liệu; P2: None/{} | - | không có biên số – chỉ phân hoạch |
| event.tags tồn tại | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| feature flag present_multiple_times | P1: bật; P2: tắt | - | không có biên số – chỉ phân hoạch |
| event.has_active_tracks | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| số event.content_locales | P1: 1; P2: >=2 | - | 1, 2 |
| số submission_types & duration.required | P1: 1 type; P2: >=2 type và duration không required | - | 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U003-BB-01 | instance: P1; anonymise: P1; event.tags: P2; present_multiple_times: P2; has_active_tracks: P2; content_locales: P1; submission_types: P2 | event có 2 type, duration không required, không tag, không track active, 1 content locale, flag present_multiple_times tắt | SubmissionOrgaForm(event) | Có field 'state' (không có choice 'draft', initial='submitted'); có room/start/end; không có tags, track, content_locale, slot_count; help_text duration có thêm duration_help | Đúng như kết quả mong đợi | Pass |
| U003-BB-02 | instance: P2; slot wip: P1; event.tags: P1; present_multiple_times: P1; has_active_tracks: P1; content_locales: P2; submission_types: P1 | instance accepted có slot wip room R1 start 10:00 end 10:30; event có tag T1, track active T1, content_locales ['en','de'], 1 type, flag present_multiple_times bật | SubmissionOrgaForm(event, instance=inst) | Không có 'state'; room.initial=R1, start/end initial = local_start/local_end; tags queryset={T1} required=False; có 'slot_count'; track queryset={T1}; content_locale.choices = named_content_locales; help_text duration không thêm duration_help | Đúng như kết quả mong đợi | Pass |
| U003-BB-03 | instance: P2; slot wip: P2 | instance confirmed không slot | Form(event, instance=inst) | Có room/start/end với initial=None | Đúng như kết quả mong đợi | Pass |
| U003-BB-04 | instance: P3 | instance submitted | Form(event, instance=inst) | Không có 'state', không có room/start/end | Đúng như kết quả mong đợi | Pass |
| U003-BB-05 | anonymise: P2; instance.anonymised: P1 | inst title='Real', anonymised={'title':'Anon'} | Form(event, instance=inst, anonymise=True) | initial['title']='Anon'; các field khác lấy từ instance; form.instance là instance mới (không bind instance cũ); không có 'state' | Đúng như kết quả mong đợi | Pass |
| U003-BB-06 | anonymise: P2; instance.anonymised: P2 | inst title='Real', anonymised=None | Form(event, instance=inst, anonymise=True) | initial['title']='Real' | Đúng như kết quả mong đợi | Pass |
| U003-BB-07 | instance: P1; anonymise: P2 | - | Form(event, anonymise=True) không instance | Mong đợi: lỗi rõ ràng hoặc form rỗng; thực tế AttributeError 'NoneType' object has no attribute 'anonymised' [NGHI LỖI: anonymise=True không kiểm tra instance None] | XFAIL (NGHI LỖI: anonymise=True không kiểm tra instance None (AttributeError)) | XFAIL |
