# U359 · `AddSpeakerForm._render_invite` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 135–154)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U359_AddSpeakerForm__render_invite.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.submission | P1: None -> context chỉ có event; P2: có submission -> thêm vào context | - | không có biên số – chỉ phân hoạch |
| locale | P1: ngôn ngữ event hỗ trợ ('en','de') | P2: mã không hỗ trợ ('xx') | không có biên số – chỉ phân hoạch |
| placeholder trong template | P1: placeholder có trong context -> thay; P2: placeholder không có -> giữ nguyên (raise_on_missing=False) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U359-BB-01 | self.submission: P1; locale: P1; placeholder trong template: P1 | event 'Demo'; template subject i18n {'en':'{event_name} invite','de':'{event_name} Einladung'}, text {'en':'Hi {event_name}','de':'Hallo {event_name}'}; submission=None | _render_invite('de') | Trả về {'subject':'Demo Einladung','text':'Hallo Demo'} (kiểu str) | Đúng như kết quả mong đợi | Pass |
| U359-BB-02 | self.submission: P2; placeholder trong template: P2 | submission title 'My Talk'; text 'About {submission_title} {foo}' | _render_invite('en') | text=='About My Talk {foo}' (placeholder thiếu giữ nguyên, không ném KeyError) | Đúng như kết quả mong đợi | Pass |
| U359-BB-03 | locale: P2 | template i18n {'en':'Invite'} | _render_invite('xx') | Không ném exception; subject là chuỗi dự phòng 'Invite' | Đúng như kết quả mong đợi | Pass |
