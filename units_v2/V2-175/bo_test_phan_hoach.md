# V2-175 · `QuestionView.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 464–473)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_175_QuestionView_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``request.POST.get("order")``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``request.POST.get("order")``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request.POST.get("order")` | P1: chuỗi không rỗng chứa các `pk` tồn tại trong `self.object.options`, cách nhau bởi `,` | P2: thiếu tham số (`None`) hoặc chuỗi rỗng `""` → `HttpResponseBadRequest` (400); P3: chứa `pk` không tồn tại trong `self.object.options` → `Http404` | số lượng `pk` trong `order`: 0 (`""`), 1 (`"10"`), 2 (`"20,10"`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-175-BB-01 | `order`: P1 (nhiều pk hợp lệ) | `self.object.options` có các option `pk=10, 20`; `self.get` trả về HTTP 200 | `request.POST={"order": "20,10"}` | `opt20.position=0`, `opt10.position=1`, đều gọi `save(update_fields=["position"])`; trả về response của `self.get` | Đúng như kết quả mong đợi | Pass |
| V2-175-BB-02 | `order`: P2 (thiếu key `order`) | `self.object.options` có option `pk=10` | `request.POST={}` | Trả về `HttpResponseBadRequest` (status 400, nội dung `"Missing order parameter"`); không gọi `self.get` | Đúng như kết quả mong đợi | Pass |
| V2-175-BB-03 | `order`: P2 (chuỗi rỗng) | `self.object.options` có option `pk=10` | `request.POST={"order": ""}` | Trả về `HttpResponseBadRequest` (status 400, nội dung `"Missing order parameter"`); không gọi `self.get` | Đúng như kết quả mong đợi | Pass |
| V2-175-BB-04 | `order`: P3 (pk không tồn tại) | `self.object.options` chỉ có option `pk=10` | `request.POST={"order": "10,999"}` | Ném `Http404` khi xử lý `pk="999"` | Đúng như kết quả mong đợi | Pass |
