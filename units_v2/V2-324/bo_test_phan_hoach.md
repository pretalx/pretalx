# U288 · `VerifyView.get_success_url` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/auth.py` (dòng 83–87)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U288_VerifyView_get_success_url.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `request.user == user`, `session['verification_next']`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.user == user | P1: cùng user; P2: khác user/anonymous | - | không có biên số – chỉ phân hoạch |
| session['verification_next'] | P1: có URL; P2: thiếu hoặc rỗng -> dùng target | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U288-BB-01 | request.user == user: P1; session['verification_next']: P1 | request.user=u; session['verification_next']='/orga/event/demo/' | get_success_url(u) | Trả về '/orga/event/demo/'; khóa verification_next bị xóa khỏi session | Đúng như kết quả mong đợi | Pass |
| U288-BB-02 | session['verification_next']: P2 | request.user=u; session['verification_next']='' | get_success_url(u) | Trả về reverse('orga:event.list'); khóa bị pop | Đúng như kết quả mong đợi | Pass |
| U288-BB-03 | request.user == user: P2 | request.user=AnonymousUser; session có verification_next | get_success_url(u) | Trả về reverse('orga:login') + '?next=' + quote(reverse('orga:event.list')); session không bị pop | Đúng như kết quả mong đợi | Pass |
