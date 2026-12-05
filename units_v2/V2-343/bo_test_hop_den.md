# Kiểm thử Hộp đen hợp nhất — V2-343 (`TeamView.form_handler`)

- **File nguồn:** `src/pretalx/orga/views/organiser.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_343_TeamView_form_handler.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.action | P1: "update"; P2: khác "update" (vd "create", "detail") | Không có |
| Request.POST.get("form") | P1: "invite"; P2: khác "invite" (vd "team" hoặc không có) | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-343-BB-01` | Phân hoạch | action: P1 ("update"); POST["form"]: P1 ("invite") | invite_form_handler trả về response invite_resp | action="update", POST={"form": "invite"} | Gọi self.invite_form_handler(request) và trả về invite_resp; không gọi super().form_handler | Đúng như kết quả mong đợi | **Pass** |
| `V2-343-BB-02` | Phân hoạch | action: P1 ("update"); POST["form"]: P2 ("team") | super().form_handler trả về super_resp | action="update", POST={"form": "team"}, args=("a",), kwargs={"pk": 1} | Gọi super().form_handler(request, "a", pk=1) và trả về super_resp; không gọi invite_form_handler | Đúng như kết quả mong đợi | **Pass** |
| `V2-343-BB-03` | Phân hoạch | action: P2 ("create"); POST["form"]: P1 ("invite") | super().form_handler trả về super_resp | action="create", POST={"form": "invite"} | Gọi super().form_handler(request) và trả về super_resp; không gọi invite_form_handler | Đúng như kết quả mong đợi | **Pass** |
