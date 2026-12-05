# Bộ kiểm thử Hộp đen hợp nhất — V2-324 (`VerifyView.get_success_url`)

- **File nguồn:** `src/pretalx/orga/views/auth.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_324_VerifyView_get_success_url.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.user == user`, `session['verification_next']`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.user == user` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: cùng user; P2: khác user/anonymous | - | không có biên số – chỉ phân hoạch |
| `session['verification_next']` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có URL; P2: thiếu hoặc rỗng -> dùng target | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U288-BB-01` | Phân hoạch | request.user == user: P1; session['verification_next']: P1 | request.user=u; session['verification_next']='/orga/event/demo/' | get_success_url(u) | Trả về '/orga/event/demo/'; khóa verification_next bị xóa khỏi session | Đúng như kết quả mong đợi | **Pass** |
| `U288-BB-02` | Phân hoạch | session['verification_next']: P2 | request.user=u; session['verification_next']='' | get_success_url(u) | Trả về reverse('orga:event.list'); khóa bị pop | Đúng như kết quả mong đợi | **Pass** |
| `U288-BB-03` | Phân hoạch | request.user == user: P2 | request.user=AnonymousUser; session có verification_next | get_success_url(u) | Trả về reverse('orga:login') + '?next=' + quote(reverse('orga:event.list')); session không bị pop | Đúng như kết quả mong đợi | **Pass** |
