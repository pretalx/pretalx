# U291 · `OrganiserDetail.get_context_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 336–343)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U291_OrganiserDetail_get_context_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `request.user.is_administrator`, `request.organiser`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.user.is_administrator | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| request.organiser | P1: có; P2: None/không có thuộc tính | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U291-BB-01 | request.user.is_administrator: P1; request.organiser: P1 | user is_administrator=True; request.organiser=org | GET trang organiser | context['submit_buttons_extra']==[delete_link(org.orga_urls.delete)]; context['submit_buttons'] là list 1 Button | Đúng như kết quả mong đợi | Pass |
| U291-BB-02 | request.user.is_administrator: P2 | user thường có quyền organiser; request.organiser=org | GET trang organiser | 'submit_buttons_extra' không có; submit_buttons có 1 Button | Đúng như kết quả mong đợi | Pass |
| U291-BB-03 | request.organiser: P2 | admin; request không có thuộc tính organiser | get_context_data() | Không AttributeError; không có 'submit_buttons_extra'; submit_buttons có 1 Button | Đúng như kết quả mong đợi | Pass |
