# Kiểm thử Hộp đen hợp nhất — V2-133 (`SubmissionSerializer.get_resources`)

- **File nguồn:** `src/pretalx/api/serializers/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_133_SubmissionSerializer_get_resources.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Resource.link (khóa sắp xếp) | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | số resource: 0, 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Context['public_resources'], Resource.url, Resource.is_public, Expand 'resources'.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Context['public_resources'] | P1: thiếu (True); P2: True; P3: False | — |
| Resource.url | P1: link có giá trị; P2: file upload (url build từ base) | P3: url rỗng/None (không link, không file) |
| Resource.is_public | P1: True; P2: False | — |
| Resource.link (khóa sắp xếp) | P1: link chuỗi; P2: link None/'' (sắp như '') | — |
| Expand 'resources' | P1: không; P2: có | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U113-BB-01` | Phân hoạch | context: P1; url: P1; public: P1; sort: P1; expand: P1 | r1 public link='https://b.org', r2 public link='https://a.org' | context={} | Trả về [r2.pk, r1.pk] (sắp theo link) | Đúng như kết quả mong đợi | **Pass** |
| `U113-BB-02` | Phân hoạch | context: P2; url: P2; public: P1; sort: P2; expand: P2 | r5 public là file upload (link=None, url build từ base); ?expand=resources | context={'public_resources': True} | Trả về list dict serialize của r5 (link None sắp như '', không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `U113-BB-03` | Phân hoạch | context: P3; url: P1; public: P2; sort: P1; expand: P1 | r3 private link='https://c.org' | context={'public_resources': False} | Trả về [r3.pk] | Đúng như kết quả mong đợi | **Pass** |
| `U113-BB-04` | Phân hoạch | url: P3 | r4 public, link='' và không file | context={} | r4 bị loại → [] | Đúng như kết quả mong đợi | **Pass** |
| `U113-BB-05` | Biên | số resource: 0 | Submission không resource | context={} | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `U113-BB-06` | Cận biên | số resource: 1 | Submission có r1 public link='https://b.org' | context={} | Trả về [r1.pk] | Đúng như kết quả mong đợi | **Pass** |
