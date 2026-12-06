# Kiểm thử Hộp đen hợp nhất — V2-133 (`SubmissionSerializer.get_resources`)

- **File nguồn:** `src/pretalx/api/serializers/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_133_SubmissionSerializer_get_resources.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số tài nguyên của bài nộp (obj.resources) | Số lượng phần tử (bước nhảy 1) | 3 tài nguyên | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Cờ tài nguyên công khai (context["public_resources"]), Đường dẫn tài nguyên (resource.url), Trạng thái công khai (resource.is_public), Liên kết sắp xếp (resource.link), Tham số mở rộng tài nguyên (expand).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Cờ tài nguyên công khai (context["public_resources"]) | P1: không truyền (mặc định True); P2: True; P3: False | Không áp dụng |
| Đường dẫn tài nguyên (resource.url) | P1: có liên kết web; P2: có tệp tải lên | P3: rỗng hoặc None (không liên kết và không tệp → bị loại) |
| Trạng thái công khai (resource.is_public) | P1: công khai (True); P2: nội bộ (False) | Không áp dụng |
| Liên kết sắp xếp (resource.link) | P1: chuỗi liên kết có giá trị; P2: rỗng hoặc None (xếp đầu như chuỗi rỗng) | Không áp dụng |
| Tham số mở rộng tài nguyên (expand) | P1: không mở rộng (trả danh sách mã); P2: có mở rộng (trả dữ liệu chi tiết) | Không áp dụng |
| Số tài nguyên của bài nộp (obj.resources) | P1: rỗng (0 phần tử); P2: có từ 1 phần tử trở lên | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-133-BB-01` | Phân hoạch | context: P1; url: P1; is_public: P1; link: P1; expand: P1 | r1 public link='https://b.org', r2 public link='https://a.org' | context={} | Trả về [r2.pk, r1.pk] (sắp theo link) | Đúng như kết quả mong đợi | **Pass** |
| `V2-133-BB-02` | Phân hoạch | context: P2; url: P2; is_public: P1; link: P2; expand: P2 | r5 public là file upload (link=None, url build từ base); ?expand=resources | context={'public_resources': True} | Trả về list dict serialize của r5 (link None sắp như '', không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-133-BB-03` | Phân hoạch | context: P3; url: P1; is_public: P2; link: P1; expand: P1 | r3 private link='https://c.org' | context={'public_resources': False} | Trả về [r3.pk] | Đúng như kết quả mong đợi | **Pass** |
| `V2-133-BB-04` | Phân hoạch | url: P3 | r4 public, link='' và không file | context={} | r4 bị loại → [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-133-BB-05` | Biên | số tài nguyên (obj.resources) = 0 | Submission không resource | context={} | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-133-BB-06` | Cận biên | số tài nguyên (obj.resources) = 1 | Submission có r1 public link='https://b.org' | context={} | Trả về [r1.pk] | Đúng như kết quả mong đợi | **Pass** |
| `V2-133-BB-07` | Cận biên | số tài nguyên (obj.resources) = 2 | Submission có r1 (link='https://b.org') và r2 (link='https://a.org') | context={} | Trả về [r2.pk, r1.pk] | Đúng như kết quả mong đợi | **Pass** |
