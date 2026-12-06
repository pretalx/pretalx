# Kiểm thử Hộp đen hợp nhất — V2-002 (`SubmissionOrgaForm.__init__`)

- **File nguồn:** `src/pretalx/submission/interfaces/forms/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_002_SubmissionOrgaForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số ngôn ngữ nội dung của sự kiện | Số lượng (bước nhảy 1) | 3 ngôn ngữ (Anh, Đức, Pháp) | 0 ngôn ngữ (cận dưới), 1 ngôn ngữ (biên), 2 ngôn ngữ (cận trên) |
| Số loại bài nộp của sự kiện (khi thời lượng không bắt buộc) | Số lượng (bước nhảy 1) | 3 loại bài | 0 loại (cận dưới), 1 loại (biên), 2 loại (cận trên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trạng thái bài nộp truyền vào, Lịch chiếu nháp của bài nộp, Chế độ ẩn danh, Dữ liệu ẩn danh đi kèm (khi bật chế độ ẩn danh), Nhãn (tag) của sự kiện, Tính năng trình bày nhiều lần, Chủ đề (track) đang hoạt động của sự kiện.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số ngôn ngữ nội dung của sự kiện | P1: Đúng 1 ngôn ngữ; P2: Từ 2 ngôn ngữ trở lên | I1: 0 ngôn ngữ (danh sách rỗng) |
| Số loại bài nộp của sự kiện (khi thời lượng không bắt buộc) | P1: Đúng 1 loại bài; P2: Từ 2 loại bài trở lên | I1: 0 loại bài (danh sách rỗng) |
| Trạng thái bài nộp truyền vào | P1: Bài mới; P2: Đã duyệt / đã xác nhận; P3: Đã lưu ở trạng thái khác | — |
| Lịch chiếu nháp của bài nộp | P1: Có lịch chiếu (đã có giờ bắt đầu); P2: Không có lịch | — |
| Chế độ ẩn danh | P1: Tắt; P2: Bật | — |
| Dữ liệu ẩn danh đi kèm (khi bật chế độ ẩn danh) | P1: Có dữ liệu ẩn danh; P2: Trống / không có | — |
| Nhãn (tag) của sự kiện | P1: Có ít nhất 1 nhãn; P2: Không có nhãn nào | — |
| Tính năng trình bày nhiều lần | P1: Bật; P2: Tắt | — |
| Chủ đề (track) đang hoạt động của sự kiện | P1: Có chủ đề hoạt động; P2: Không có | — |

## 3. Bảng Test Case Hộp đen hợp nhất (13 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-002-BB-01` | Phân hoạch | instance: P1; anonymise: P1; event.tags: P2; present_multiple_times: P2; has_active_tracks: P2; content_locales: P1; submission_types: P2 | event có 2 type, duration không required, không tag, không track active, 1 content locale, flag present_multiple_times tắt | SubmissionOrgaForm(event) | Có field 'state' (không có choice 'draft', initial='submitted'); có room/start/end; không có tags, track, content_locale, slot_count; help_text duration có thêm duration_help | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-02` | Phân hoạch | instance: P2; slot wip: P1; event.tags: P1; present_multiple_times: P1; has_active_tracks: P1; content_locales: P2; submission_types: P1 | instance accepted có slot wip room R1 start 10:00 end 10:30; event có tag T1, track active T1, content_locales ['en','de'], 1 type, flag present_multiple_times bật | SubmissionOrgaForm(event, instance=inst) | Không có 'state'; room.initial=R1, start/end initial = local_start/local_end; tags queryset={T1} required=False; có 'slot_count'; track queryset={T1}; content_locale.choices = named_content_locales; help_text duration không thêm duration_help | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-03` | Phân hoạch | instance: P2; slot wip: P2 | instance confirmed không slot | Form(event, instance=inst) | Có room/start/end với initial=None | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-04` | Phân hoạch | instance: P3 | instance submitted | Form(event, instance=inst) | Không có 'state', không có room/start/end | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-05` | Phân hoạch | anonymise: P2; instance.anonymised: P1 | inst title='Real', anonymised={'title':'Anon'} | Form(event, instance=inst, anonymise=True) | initial['title']='Anon'; các field khác lấy từ instance; form.instance là instance mới (không bind instance cũ); không có 'state' | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-06` | Phân hoạch | anonymise: P2; instance.anonymised: P2 | inst title='Real', anonymised=None | Form(event, instance=inst, anonymise=True) | initial['title']='Real' | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-07` | Phân hoạch | instance: P1; anonymise: P2 | - | Form(event, anonymise=True) không instance | Mong đợi: lỗi rõ ràng hoặc form rỗng; thực tế AttributeError 'NoneType' object has no attribute 'anonymised' [NGHI LỖI: anonymise=True không kiểm tra instance None] | Fail (NGHI LỖI: anonymise=True không kiểm tra instance None (AttributeError)) | **Fail** |
| `V2-002-BB-08` | Cận biên | event.content_locales: len = 0 (B - 1, ngoài miền hợp lệ) | submission_types=3 (Norm), anonymise=False, instance=None | SubmissionOrgaForm(event) với content_locales=[] | Giữ field content_locale với choices=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-09` | Biên | event.content_locales: len = 1 (B) | submission_types=3 (Norm), anonymise=False, instance=None | SubmissionOrgaForm(event) với content_locales=['en'] | Không có field 'content_locale' | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-10` | Cận biên | event.content_locales: len = 2 (B + 1) | submission_types=3 (Norm), anonymise=False, instance=None | SubmissionOrgaForm(event) với content_locales=['en','de'] | Có field 'content_locale', choices = named_content_locales | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-11` | Cận biên | event.submission_types: count = 0 (B - 1, ngoài miền hợp lệ) | content_locales=['en','de','fr'] (Norm), duration không bắt buộc, anonymise=False, instance=None | SubmissionOrgaForm(event) với 0 submission_type (stub rỗng) | help_text của duration không thêm duration_help | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-12` | Biên | event.submission_types: count = 1 (B) | content_locales=['en','de','fr'] (Norm), duration không bắt buộc, anonymise=False, instance=None | SubmissionOrgaForm(event) với 1 submission_type | help_text của duration không thêm duration_help | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-13` | Cận biên | event.submission_types: count = 2 (B + 1) | content_locales=['en','de','fr'] (Norm), duration không bắt buộc, anonymise=False, instance=None | SubmissionOrgaForm(event) với 2 submission_type | help_text của duration có thêm duration_help | Đúng như kết quả mong đợi | **Pass** |
