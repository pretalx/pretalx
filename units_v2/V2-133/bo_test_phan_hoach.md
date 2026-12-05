# U113 · `SubmissionSerializer.get_resources` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/submission.py` (dòng 280–289)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U113_SubmissionSerializer_get_resources.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `resource.link (khóa sắp xếp)`, `context['public_resources']`, `resource.url`, `resource.is_public`, `expand 'resources'`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`resource.link (khóa sắp xếp)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| context['public_resources'] | P1: thiếu (True); P2: True; P3: False |  | không có biên số – chỉ phân hoạch |
| resource.url | P1: link có giá trị; P2: file upload (url build từ base) | P3: url rỗng/None (không link, không file) | không có biên số – chỉ phân hoạch |
| resource.is_public | P1: True; P2: False |  | không có biên số – chỉ phân hoạch |
| resource.link (khóa sắp xếp) | P1: link chuỗi; P2: link None/'' (sắp như '') |  | số resource: 0, 1, 2 |
| expand 'resources' | P1: không; P2: có |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U113-BB-01 | context: P1; url: P1; public: P1; sort: P1; expand: P1 | r1 public link='https://b.org', r2 public link='https://a.org' | context={} | Trả về [r2.pk, r1.pk] (sắp theo link) | Đúng như kết quả mong đợi | Pass |
| U113-BB-02 | context: P2; url: P2; public: P1; sort: P2; expand: P2 | r5 public là file upload (link=None, url build từ base); ?expand=resources | context={'public_resources': True} | Trả về list dict serialize của r5 (link None sắp như '', không lỗi) | Đúng như kết quả mong đợi | Pass |
| U113-BB-03 | context: P3; url: P1; public: P2; sort: P1; expand: P1 | r3 private link='https://c.org' | context={'public_resources': False} | Trả về [r3.pk] | Đúng như kết quả mong đợi | Pass |
| U113-BB-04 | url: P3 | r4 public, link='' và không file | context={} | r4 bị loại → [] | Đúng như kết quả mong đợi | Pass |
