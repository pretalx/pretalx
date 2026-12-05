# V2-224 · `BaseCfPStep.get_prev_url` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 72–75)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_224_BaseCfPStep_get_prev_url.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.get_prev_applicable(request)` (bước trước khả dụng với `request`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.get_prev_applicable(request)` (bước trước khả dụng với `request`) | P1: tồn tại bước trước (`prev` truthy) → trả về `prev.get_step_url(request, query={"draft": False})`; P2: không có bước trước (`prev` là `None`) → trả về `None` | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-224-BB-01 | `prev`: P1 (có bước trước) | `self.get_prev_applicable(request)` trả về `prev` với `get_step_url` trả về `"/demo/submit/info/?draft=False"` | `get_prev_url(request)` | Trả về `"/demo/submit/info/?draft=False"` và gọi `prev.get_step_url(request, query={"draft": False})` | Đúng như kết quả mong đợi | Pass |
| V2-224-BB-02 | `prev`: P2 (không có bước trước) | `self.get_prev_applicable(request)` trả về `None` | `get_prev_url(request)` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
