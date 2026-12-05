# Bộ kiểm thử Hộp đen hợp nhất — V2-117 (`ReviewAssignmentForm.__init__`)

- **File nguồn:** `src/pretalx/orga/forms/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_117_ReviewAssignmentForm___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `reviewers` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử queryset: 0, 1, nhiều (phân biệt 'is not None').
  - `đội reviewer của event` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số team: 0, 1, 2 (trùng track).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `review_mapping`, `submissions`, `event`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `review_mapping` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: dict khác rỗng -> giữ nguyên; P2: None hoặc {} -> {} | - | Không có biên số – chỉ phân hoạch |
| `reviewers` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None -> event.reviewers.order_by('name'); P2: queryset truyền vào (kể cả rỗng) -> dùng nguyên | - | số phần tử queryset: 0, 1, nhiều (phân biệt 'is not None') |
| `submissions` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None -> event.submissions.order_by('title'); P2: queryset truyền vào | - | Không có biên số – chỉ phân hoạch |
| `đội reviewer của event` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: team có limit_tracks -> thành viên vào reviewers_by_track[track]; P2: team không limit_tracks -> reviewers_by_track[None]; P3: không có team | - | số team: 0, 1, 2 (trùng track) |
| `event` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: Event hợp lệ | P2: event=None (mặc định) | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U166-BB-01` | Phân hoạch | review_mapping: P1; reviewers: P1; submissions: P1; đội reviewer của event: P1; event: P1 | event demo có reviewer u2 'Bob', u1 'Alice'; submission 'Zeta','Alpha','Beta'; team reviewer T members {u1,u2}, limit_tracks {Track1, Track2} | ReviewAssignmentForm(event=demo, review_mapping={'u1':['S1']}) | form.review_mapping=={'u1':['S1']}; list(form.reviewers)==[u1 Alice, u2 Bob]; thứ tự submissions [Alpha, Beta, Zeta]; reviewers_by_track[Track1]=={u1,u2}; reviewers_by_track[Track2]=={u1,u2}; khóa None không tồn tại | Đúng như kết quả mong đợi | **Pass** |
| `U166-BB-02` | Phân hoạch | review_mapping: P2; reviewers: P2; submissions: P2; đội reviewer của event: P2 | event demo có user u3, submission 'Beta'; team reviewer không giới hạn track, members {u3} | ReviewAssignmentForm(event=demo, review_mapping=None, reviewers=User.objects.filter(pk=u3.pk), submissions=demo.submissions.filter(title='Beta')) | form.review_mapping=={}; list(form.reviewers)==[u3]; list(form.submissions)==[Beta]; reviewers_by_track[None]=={u3} | Đúng như kết quả mong đợi | **Pass** |
| `U166-BB-03` | Phân hoạch | đội reviewer của event: P3 | event demo không có team reviewer | ReviewAssignmentForm(event=demo) | reviewers_by_track rỗng (len==0) | Đúng như kết quả mong đợi | **Pass** |
| `U166-BB-04` | Phân hoạch | event: P2 | - | ReviewAssignmentForm(event=None, reviewers=qs, submissions=qs) | Mong đợi lỗi rõ ràng do thiếu event; thực tế ném AttributeError từ event_reviewer_teams(None) [NGHI LỖI: event mặc định None nhưng là bắt buộc, không được kiểm tra] | XFAIL (NGHI LỖI: event=None không được kiểm tra, ném AttributeError thay vì lỗi rõ ràng) | **XFAIL** |
| `U166-BB-05` | Biên | reviewers: 0 phần tử (P2) | event có 2 reviewer | ReviewAssignmentForm(event=demo, reviewers=User.objects.none()) | form.reviewers rỗng (không fallback về event.reviewers vì không phải None) | Đúng như kết quả mong đợi | **Pass** |
| `U166-BB-06` | Cận biên | reviewers: 1 phần tử | event có 2 reviewer u1,u2 | ReviewAssignmentForm(event=demo, reviewers=User.objects.filter(pk=u1.pk)) | list(form.reviewers)==[u1] | Đúng như kết quả mong đợi | **Pass** |
| `U166-BB-07` | Cận biên | số team: 2 trùng track | team A {u1} limit Track1; team B {u2} limit Track1 | ReviewAssignmentForm(event=demo) | reviewers_by_track[Track1]=={u1,u2} (hợp tập) | Đúng như kết quả mong đợi | **Pass** |
