# Kiểm thử Hộp đen hợp nhất — V2-046 (`InfoStep.get_resource_formset`)

- **File nguồn:** `src/pretalx/cfp/flow/steps.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_046_InfoStep_get_resource_formset.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số tệp tài nguyên lưu tạm (_get_stored_resource_files) | Số lượng phần tử (bước nhảy 1) | 2 tệp | Mốc rỗng 0: 0, 1 (không thể < 0) |
| Số mục tài nguyên trong phiên (cfp_session["data"]["info__resources"]) | Số lượng phần tử (bước nhảy 1) | 2 mục | Mốc rỗng 0: 0, 1 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Bật tính năng tài nguyên (_resources_enabled), Bài nộp hiện tại (submission), Lấy dữ liệu từ bộ nhớ tạm (from_storage), Phương thức yêu cầu (request.method).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bật tính năng tài nguyên (_resources_enabled) | P1: Tắt (False) → trả về None; P2: Bật (True) → tạo formset | — |
| Bài nộp hiện tại (submission) | P1: Có đối tượng bài nộp (dùng submission.resources.all()); P2: None → dùng Resource.objects.none() | — |
| Lấy dữ liệu từ bộ nhớ tạm (from_storage) | P1: Tắt (False); P2: Bật (True) | — |
| Phương thức yêu cầu (request.method) | P1: "POST"; P2: Khác "POST" (vd "GET") | — |
| Danh sách tệp lưu tạm (_get_stored_resource_files) | P1: Rỗng {}; P2: Có khóa mới chưa có trong request.FILES; P3: Có khóa trùng request.FILES (giữ tệp mới tải lên) | — |
| Dữ liệu tài nguyên trong phiên (cfp_session["data"]["info__resources"]) | P1: Không rỗng; P2: Rỗng hoặc không tồn tại | — |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-046-BB-01` | Phân hoạch | _resources_enabled: P1 | _resources_enabled=False | submission=None, from_storage=False | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-02` | Phân hoạch | _resources_enabled: P2; submission: P1; from_storage: P1; method: P1; stored_files: P2 | POST có FILES={"f1": new1}, stored files {"f2": old2} | submission=sub, from_storage=False | Formset với data=POST, files={"f1": new1, "f2": old2}, queryset=sub.resources.all(), prefix="resource" | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-03` | Phân hoạch | method: P1; from_storage: P1; stored_files: P3 | POST có FILES={"f1": new1}, stored files {"f1": old1} | submission=None, from_storage=False | Formset giữ files["f1"] == new1 (không bị ghi đè bởi old1), queryset=Resource.objects.none() | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-04` | Phân hoạch | method: P1; from_storage: P2; info__resources: P1 | POST nhưng from_storage=True, cfp_session có info__resources={"k": "v"} | submission=sub, from_storage=True | Formset khởi tạo từ QueryDict chứa {"k": "v"}, files=self.get_files(), prefix="resource" | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-05` | Phân hoạch | method: P2; info__resources: P2 | GET, cfp_session={} | submission=None, from_storage=False | Formset khởi tạo không có data/files, chỉ có queryset và prefix="resource" | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-06` | Biên | stored_files: 0 tệp ({}) | POST, FILES={"a": "v1"}, _get_stored_resource_files() == {} | submission=None, from_storage=False | Formset với files={"a": "v1"} (vòng lặp 0 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-07` | Cận biên | stored_files: 1 tệp | POST, FILES={}, _get_stored_resource_files() == {"f1": "v1"} | submission=None, from_storage=False | Formset với files={"f1": "v1"} (vòng lặp 1 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-08` | Cận biên | stored_files: 2 tệp | POST, FILES={}, _get_stored_resource_files() == {"f1": "v1", "f2": "v2"} | submission=None, from_storage=False | Formset với files={"f1": "v1", "f2": "v2"} (vòng lặp 2 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-09` | Biên | info__resources: 0 mục ({}) | GET, cfp_session={"data": {"info__resources": {}}} | submission=None, from_storage=False | Formset không có data/files | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-10` | Cận biên | info__resources: 1 mục | GET, cfp_session={"data": {"info__resources": {"r": "1"}}} | submission=None, from_storage=False | Formset với data chứa "r": "1" | Đúng như kết quả mong đợi | **Pass** |
