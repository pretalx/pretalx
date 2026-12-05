# Bộ kiểm thử Hộp đen hợp nhất — V2-342 (`TeamView.invite_form`)

- **File nguồn:** `src/pretalx/orga/views/organiser.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_342_TeamView_invite_form.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.action`, `self.object`, `self.request.method`, `self.request.POST.get("form")`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.action` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: ∈ ("update", "detail") → tạo form; P2: ∉ ("update", "detail") (vd "create", "list") → trả về None | Không có | không có biên số – chỉ phân hoạch |
| `self.object` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng tồn tại (truthy); P2: None (falsy) → trả về None | Không có | không có biên số – chỉ phân hoạch |
| `self.request.method` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: "POST"; P2: khác "POST" (vd "GET") | Không có | không có biên số – chỉ phân hoạch |
| `self.request.POST.get("form")` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: "invite"; P2: khác "invite" hoặc không có | Không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-342-BB-01` | Phân hoạch | action: P2; object: P1 | self.object là đối tượng Team giả | action="create", GET | Trả về None, không khởi tạo TeamInviteForm | Đúng như kết quả mong đợi | **Pass** |
| `V2-342-BB-02` | Phân hoạch | action: P1 ("update"); object: P2 (None) | self.object = None | action="update", GET | Trả về None, không khởi tạo TeamInviteForm | Đúng như kết quả mong đợi | **Pass** |
| `V2-342-BB-03` | Phân hoạch | action: P1 ("update"); object: P1; method: P1 ("POST"); POST["form"]: P1 ("invite") | self.object tồn tại | action="update", POST={"form": "invite", "invite-email": "a@b.com"} | Trả về TeamInviteForm(self.request.POST, prefix="invite") | Đúng như kết quả mong đợi | **Pass** |
| `V2-342-BB-04` | Phân hoạch | action: P1 ("detail"); object: P1; method: P2 ("GET") | self.object tồn tại | action="detail", GET | Trả về TeamInviteForm(None, prefix="invite") | Đúng như kết quả mong đợi | **Pass** |
| `V2-342-BB-05` | Phân hoạch | action: P1 ("update"); object: P1; method: P1 ("POST"); POST["form"]: P2 ("team") | self.object tồn tại | action="update", POST={"form": "team"} | Trả về TeamInviteForm(None, prefix="invite") | Đúng như kết quả mong đợi | **Pass** |
