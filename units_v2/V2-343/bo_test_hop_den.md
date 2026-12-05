# Bộ kiểm thử Hộp đen hợp nhất — V2-343 (`TeamView.form_handler`)

- **File nguồn:** `src/pretalx/orga/views/organiser.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_343_TeamView_form_handler.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.action`, `request.POST.get("form")`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.action` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: "update"; P2: khác "update" (vd "create", "detail") | Không có | không có biên số – chỉ phân hoạch |
| `request.POST.get("form")` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: "invite"; P2: khác "invite" (vd "team" hoặc không có) | Không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-343-BB-01` | Phân hoạch | action: P1 ("update"); POST["form"]: P1 ("invite") | invite_form_handler trả về response invite_resp | action="update", POST={"form": "invite"} | Gọi self.invite_form_handler(request) và trả về invite_resp; không gọi super().form_handler | Đúng như kết quả mong đợi | **Pass** |
| `V2-343-BB-02` | Phân hoạch | action: P1 ("update"); POST["form"]: P2 ("team") | super().form_handler trả về super_resp | action="update", POST={"form": "team"}, args=("a",), kwargs={"pk": 1} | Gọi super().form_handler(request, "a", pk=1) và trả về super_resp; không gọi invite_form_handler | Đúng như kết quả mong đợi | **Pass** |
| `V2-343-BB-03` | Phân hoạch | action: P2 ("create"); POST["form"]: P1 ("invite") | super().form_handler trả về super_resp | action="create", POST={"form": "invite"} | Gọi super().form_handler(request) và trả về super_resp; không gọi invite_form_handler | Đúng như kết quả mong đợi | **Pass** |
