# V2-353 · `SubmissionContent.object` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 543–551)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_353_SubmissionContent_object.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `Kết quả tìm kiếm `get_object_or_404(self.get_queryset(), code__iexact=code)``, ``self.request.path` (khi không tìm thấy đối tượng)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Kết quả tìm kiếm `get_object_or_404(self.get_queryset(), code__iexact=code)` | P1: tìm thấy đối tượng → trả về đối tượng; P2: không tìm thấy (`Http404`) → kiểm tra `self.request.path` | Không có | không có biên số – chỉ phân hoạch |
| `self.request.path` (khi không tìm thấy đối tượng) | P1: `path.rstrip("/")` kết thúc bằng `"/new"` (có hoặc không có `/` cuối) → trả về `None`; P2: không kết thúc bằng `"/new"` → trả về đối tượng `Http404` | Không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-353-BB-01 | tìm kiếm: P1 (tìm thấy) | `get_object_or_404` trả về `submission` | `kwargs={"code": "ABC123"}`, `path="/orga/event/e/submissions/ABC123/"` | Trả về đúng đối tượng `submission` | Đúng như kết quả mong đợi | Pass |
| V2-353-BB-02 | tìm kiếm: P2 (`Http404`); `path`: P1 (`.../new/`) | `get_object_or_404` ném `Http404("not found")` | `kwargs={}`, `path="/orga/event/e/submissions/new/"` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-353-BB-03 | tìm kiếm: P2 (`Http404`); `path`: P1 (`.../new` không dấu `/` cuối) | `get_object_or_404` ném `Http404("not found")` | `kwargs={}`, `path="/orga/event/e/submissions/new"` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-353-BB-04 | tìm kiếm: P2 (`Http404`); `path`: P2 (không kết thúc bằng `"/new"`) | `get_object_or_404` ném `err = Http404("not found")` | `kwargs={"code": "NOPE"}`, `path="/orga/event/e/submissions/NOPE/"` | Trả về chính đối tượng `err` (`isinstance(result, Http404)`) | Đúng như kết quả mong đợi | Pass |
