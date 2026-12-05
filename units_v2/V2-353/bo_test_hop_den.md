# Kiểm thử Hộp đen hợp nhất — V2-353 (`SubmissionContent.object`)

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_353_SubmissionContent_object.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Kết quả tìm kiếm get_object_or_404(self.get_queryset(), code__iexact=code) | P1: tìm thấy đối tượng → trả về đối tượng; P2: không tìm thấy (Http404) → kiểm tra self.request.path | Không có |
| Self.request.path (khi không tìm thấy đối tượng) | P1: path.rstrip("/") kết thúc bằng "/new" (có hoặc không có / cuối) → trả về None; P2: không kết thúc bằng "/new" → trả về đối tượng Http404 | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-353-BB-01` | Phân hoạch | tìm kiếm: P1 (tìm thấy) | get_object_or_404 trả về submission | kwargs={"code": "ABC123"}, path="/orga/event/e/submissions/ABC123/" | Trả về đúng đối tượng submission | Đúng như kết quả mong đợi | **Pass** |
| `V2-353-BB-02` | Phân hoạch | tìm kiếm: P2 (Http404); path: P1 (.../new/) | get_object_or_404 ném Http404("not found") | kwargs={}, path="/orga/event/e/submissions/new/" | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-353-BB-03` | Phân hoạch | tìm kiếm: P2 (Http404); path: P1 (.../new không dấu / cuối) | get_object_or_404 ném Http404("not found") | kwargs={}, path="/orga/event/e/submissions/new" | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-353-BB-04` | Phân hoạch | tìm kiếm: P2 (Http404); path: P2 (không kết thúc bằng "/new") | get_object_or_404 ném err = Http404("not found") | kwargs={"code": "NOPE"}, path="/orga/event/e/submissions/NOPE/" | Trả về chính đối tượng err (isinstance(result, Http404)) | Đúng như kết quả mong đợi | **Pass** |
