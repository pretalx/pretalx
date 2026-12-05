# Kiểm thử Hộp đen hợp nhất — V2-117 (`ReviewAssignmentForm.__init__`)

- **File nguồn:** `src/pretalx/orga/forms/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_117_ReviewAssignmentForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Reviewers | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số phần tử queryset: 0, 1, nhiều (phân biệt 'is not None') |
| Đội reviewer của event | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số team: 0, 1, 2 (trùng track) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Review_mapping, Submissions, Event.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Review_mapping | P1: dict khác rỗng -> giữ nguyên; P2: None hoặc {} -> {} | — |
| Reviewers | P1: None -> event.reviewers.order_by('name'); P2: queryset truyền vào (kể cả rỗng) -> dùng nguyên | — |
| Submissions | P1: None -> event.submissions.order_by('title'); P2: queryset truyền vào | — |
| Đội reviewer của event | P1: team có limit_tracks -> thành viên vào reviewers_by_track[track]; P2: team không limit_tracks -> reviewers_by_track[None]; P3: không có team | — |
| Event | P1: Event hợp lệ | P2: event=None (mặc định) |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U166-BB-01` | Phân hoạch | review_mapping: P1; reviewers: P1; submissions: P1; đội reviewer của event: P1; event: P1 | event demo có reviewer u2 'Bob', u1 'Alice'; submission 'Zeta','Alpha','Beta'; team reviewer T members {u1,u2}, limit_tracks {Track1, Track2} | ReviewAssignmentForm(event=demo, review_mapping={'u1':['S1']}) | form.review_mapping=={'u1':['S1']}; list(form.reviewers)==[u1 Alice, u2 Bob]; thứ tự submissions [Alpha, Beta, Zeta]; reviewers_by_track[Track1]=={u1,u2}; reviewers_by_track[Track2]=={u1,u2}; khóa None không tồn tại | Đúng như kết quả mong đợi | **Pass** |
| `U166-BB-02` | Phân hoạch | review_mapping: P2; reviewers: P2; submissions: P2; đội reviewer của event: P2 | event demo có user u3, submission 'Beta'; team reviewer không giới hạn track, members {u3} | ReviewAssignmentForm(event=demo, review_mapping=None, reviewers=User.objects.filter(pk=u3.pk), submissions=demo.submissions.filter(title='Beta')) | form.review_mapping=={}; list(form.reviewers)==[u3]; list(form.submissions)==[Beta]; reviewers_by_track[None]=={u3} | Đúng như kết quả mong đợi | **Pass** |
| `U166-BB-03` | Phân hoạch | đội reviewer của event: P3 | event demo không có team reviewer | ReviewAssignmentForm(event=demo) | reviewers_by_track rỗng (len==0) | Đúng như kết quả mong đợi | **Pass** |
| `U166-BB-04` | Phân hoạch | event: P2 | - | ReviewAssignmentForm(event=None, reviewers=qs, submissions=qs) | Mong đợi lỗi rõ ràng do thiếu event; thực tế ném AttributeError từ event_reviewer_teams(None) [NGHI LỖI: event mặc định None nhưng là bắt buộc, không được kiểm tra] | XFAIL (NGHI LỖI: event=None không được kiểm tra, ném AttributeError thay vì lỗi rõ ràng) | **XFAIL** |
| `U166-BB-05` | Biên | reviewers: 0 phần tử (P2) | event có 2 reviewer | ReviewAssignmentForm(event=demo, reviewers=User.objects.none()) | form.reviewers rỗng (không fallback về event.reviewers vì không phải None) | Đúng như kết quả mong đợi | **Pass** |
| `U166-BB-06` | Cận biên | reviewers: 1 phần tử | event có 2 reviewer u1,u2 | ReviewAssignmentForm(event=demo, reviewers=User.objects.filter(pk=u1.pk)) | list(form.reviewers)==[u1] | Đúng như kết quả mong đợi | **Pass** |
| `U166-BB-07` | Cận biên | số team: 2 trùng track | team A {u1} limit Track1; team B {u2} limit Track1 | ReviewAssignmentForm(event=demo) | reviewers_by_track[Track1]=={u1,u2} (hợp tập) | Đúng như kết quả mong đợi | **Pass** |
