# V2-343 · `TeamView.form_handler` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 150–153)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_343_TeamView_form_handler.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.action``, ``request.POST.get("form")``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.action` | P1: `"update"`; P2: khác `"update"` (vd `"create"`, `"detail"`) | Không có | không có biên số – chỉ phân hoạch |
| `request.POST.get("form")` | P1: `"invite"`; P2: khác `"invite"` (vd `"team"` hoặc không có) | Không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-343-BB-01 | `action`: P1 (`"update"`); `POST["form"]`: P1 (`"invite"`) | `invite_form_handler` trả về response `invite_resp` | `action="update"`, `POST={"form": "invite"}` | Gọi `self.invite_form_handler(request)` và trả về `invite_resp`; không gọi `super().form_handler` | Đúng như kết quả mong đợi | Pass |
| V2-343-BB-02 | `action`: P1 (`"update"`); `POST["form"]`: P2 (`"team"`) | `super().form_handler` trả về `super_resp` | `action="update"`, `POST={"form": "team"}`, `args=("a",)`, `kwargs={"pk": 1}` | Gọi `super().form_handler(request, "a", pk=1)` và trả về `super_resp`; không gọi `invite_form_handler` | Đúng như kết quả mong đợi | Pass |
| V2-343-BB-03 | `action`: P2 (`"create"`); `POST["form"]`: P1 (`"invite"`) | `super().form_handler` trả về `super_resp` | `action="create"`, `POST={"form": "invite"}` | Gọi `super().form_handler(request)` và trả về `super_resp`; không gọi `invite_form_handler` | Đúng như kết quả mong đợi | Pass |
