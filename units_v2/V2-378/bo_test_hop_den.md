# Kiểm thử Hộp đen hợp nhất — V2-378 (`annotate_requires_signup`)

- **File nguồn:** `src/pretalx/submission/domain/queries/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_378_annotate_requires_signup.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Tiền tố trường quan hệ (`target`) | Độ dài chuỗi (bước nhảy 1 ký tự) | `"submission"` (10 ký tự) | 0 ký tự (`""`) (không thể < 0), 1 ký tự (`"s"`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Chú thích có sẵn của tập truy vấn (`queryset.query.annotations` = `{}`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Chú thích có sẵn của tập truy vấn (`queryset.query.annotations`) | P1: đã chứa `"_annotated_requires_signup"`; P2: chưa chứa `"_annotated_requires_signup"` | — |
| Tiền tố trường quan hệ (`target`) | P1: `None` hoặc `""` (không tiền tố); P2: chuỗi không rỗng (vd `"submission"`) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-378-BB-01` | Phân hoạch | annotations: P1; target: P1 | queryset.query.annotations = {"_annotated_requires_signup": ...} | annotate_requires_signup(queryset, target=None) | Trả về nguyên queryset, không gọi queryset.annotate | Đúng như kết quả mong đợi | **Pass** |
| `V2-378-BB-02` | Phân hoạch | annotations: P2; target: P1 | queryset.query.annotations = {} | annotate_requires_signup(queryset, target=None) | Gọi queryset.annotate(_annotated_requires_signup=Case(...)) không tiền tố và trả về kết quả annotate | Đúng như kết quả mong đợi | **Pass** |
| `V2-378-BB-03` | Phân hoạch | annotations: P2; target: P2 | queryset.query.annotations = {} | annotate_requires_signup(queryset, target="submission") | Gọi queryset.annotate(_annotated_requires_signup=Case(...)) với tiền tố "submission__" cho cả 4 When và trả về kết quả annotate | Đúng như kết quả mong đợi | **Pass** |
| `V2-378-BB-04` | Biên | độ dài target = 0 ("", không thể < 0) | queryset.query.annotations = {} | annotate_requires_signup(queryset, target="") | prefix = "", các khóa When không có tiền tố (attendee_signup_required, ...) | Đúng như kết quả mong đợi | **Pass** |
| `V2-378-BB-05` | Cận biên | độ dài target = 1 ("s") | queryset.query.annotations = {} | annotate_requires_signup(queryset, target="s") | prefix = "s__", các khóa When có tiền tố "s__" (s__attendee_signup_required, ...) | Đúng như kết quả mong đợi | **Pass** |
