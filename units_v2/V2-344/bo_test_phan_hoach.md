# V2-344 · `TeamView.perform_delete` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 172–185)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_344_TeamView_perform_delete.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``warnings` (từ `check_access_permissions(self.request.organiser)`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``warnings` (từ `check_access_permissions(self.request.organiser)`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `warnings` (từ `check_access_permissions(self.request.organiser)`) | P1: danh sách rỗng `[]` → không phát cảnh báo; P2: danh sách có `>= 1` cặp `(__, message)` → phát `messages.warning` cho từng phần tử | Không có | số lượng phần tử vòng lặp `for`: `0` (biên), `1` và `2` (cận biên) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-344-BB-01 | `warnings`: P1 (`[]`) | `self.object` có `log_action`, `invites.all().delete()`, `delete()`; `check_access_permissions` trả về `[]` | `view.perform_delete()` | Ghi log `"pretalx.team.delete"`, xóa invites, xóa team, gọi `messages.success` `"The team was removed."`, không gọi `messages.warning`, trả về `True` | Đúng như kết quả mong đợi | Pass |
| V2-344-BB-02 | `warnings`: P2 (2 cảnh báo) | `check_access_permissions` trả về `[("c1", "Warn 1"), ("c2", "Warn 2")]` | `view.perform_delete()` | Thực hiện đủ thao tác xóa + `messages.success`, gọi `messages.warning` lần lượt với `"Warn 1"` và `"Warn 2"`, trả về `True` | Đúng như kết quả mong đợi | Pass |
