# U166 · `ReviewAssignmentForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/forms/review.py` (dòng 36–70)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U166_ReviewAssignmentForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `reviewers`, `đội reviewer của event`, `review_mapping`, `submissions`, `event`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`reviewers`, `đội reviewer của event`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| review_mapping | P1: dict khác rỗng -> giữ nguyên; P2: None hoặc {} -> {} | - | không có biên số – chỉ phân hoạch |
| reviewers | P1: None -> event.reviewers.order_by('name'); P2: queryset truyền vào (kể cả rỗng) -> dùng nguyên | - | số phần tử queryset: 0, 1, nhiều (phân biệt 'is not None') |
| submissions | P1: None -> event.submissions.order_by('title'); P2: queryset truyền vào | - | không có biên số – chỉ phân hoạch |
| đội reviewer của event | P1: team có limit_tracks -> thành viên vào reviewers_by_track[track]; P2: team không limit_tracks -> reviewers_by_track[None]; P3: không có team | - | số team: 0, 1, 2 (trùng track) |
| event | P1: Event hợp lệ | P2: event=None (mặc định) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U166-BB-01 | review_mapping: P1; reviewers: P1; submissions: P1; đội reviewer của event: P1; event: P1 | event demo có reviewer u2 'Bob', u1 'Alice'; submission 'Zeta','Alpha','Beta'; team reviewer T members {u1,u2}, limit_tracks {Track1, Track2} | ReviewAssignmentForm(event=demo, review_mapping={'u1':['S1']}) | form.review_mapping=={'u1':['S1']}; list(form.reviewers)==[u1 Alice, u2 Bob]; thứ tự submissions [Alpha, Beta, Zeta]; reviewers_by_track[Track1]=={u1,u2}; reviewers_by_track[Track2]=={u1,u2}; khóa None không tồn tại | Đúng như kết quả mong đợi | Pass |
| U166-BB-02 | review_mapping: P2; reviewers: P2; submissions: P2; đội reviewer của event: P2 | event demo có user u3, submission 'Beta'; team reviewer không giới hạn track, members {u3} | ReviewAssignmentForm(event=demo, review_mapping=None, reviewers=User.objects.filter(pk=u3.pk), submissions=demo.submissions.filter(title='Beta')) | form.review_mapping=={}; list(form.reviewers)==[u3]; list(form.submissions)==[Beta]; reviewers_by_track[None]=={u3} | Đúng như kết quả mong đợi | Pass |
| U166-BB-03 | đội reviewer của event: P3 | event demo không có team reviewer | ReviewAssignmentForm(event=demo) | reviewers_by_track rỗng (len==0) | Đúng như kết quả mong đợi | Pass |
| U166-BB-04 | event: P2 | - | ReviewAssignmentForm(event=None, reviewers=qs, submissions=qs) | Mong đợi lỗi rõ ràng do thiếu event; thực tế ném AttributeError từ event_reviewer_teams(None) [NGHI LỖI: event mặc định None nhưng là bắt buộc, không được kiểm tra] | XFAIL (NGHI LỖI: event=None không được kiểm tra, ném AttributeError thay vì lỗi rõ ràng) | XFAIL |
