# Kiểm thử Hộp đen hợp nhất — V2-342 (`TeamView.invite_form`)

- **File nguồn:** `src/pretalx/orga/views/organiser.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_342_TeamView_invite_form.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.action | P1: ∈ ("update", "detail") → tạo form; P2: ∉ ("update", "detail") (vd "create", "list") → trả về None | Không có |
| Self.object | P1: đối tượng tồn tại (truthy); P2: None (falsy) → trả về None | Không có |
| Self.request.method | P1: "POST"; P2: khác "POST" (vd "GET") | Không có |
| Self.request.POST.get("form") | P1: "invite"; P2: khác "invite" hoặc không có | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-342-BB-01` | Phân hoạch | action: P2; object: P1 | self.object là đối tượng Team giả | action="create", GET | Trả về None, không khởi tạo TeamInviteForm | Đúng như kết quả mong đợi | **Pass** |
| `V2-342-BB-02` | Phân hoạch | action: P1 ("update"); object: P2 (None) | self.object = None | action="update", GET | Trả về None, không khởi tạo TeamInviteForm | Đúng như kết quả mong đợi | **Pass** |
| `V2-342-BB-03` | Phân hoạch | action: P1 ("update"); object: P1; method: P1 ("POST"); POST["form"]: P1 ("invite") | self.object tồn tại | action="update", POST={"form": "invite", "invite-email": "a@b.com"} | Trả về TeamInviteForm(self.request.POST, prefix="invite") | Đúng như kết quả mong đợi | **Pass** |
| `V2-342-BB-04` | Phân hoạch | action: P1 ("detail"); object: P1; method: P2 ("GET") | self.object tồn tại | action="detail", GET | Trả về TeamInviteForm(None, prefix="invite") | Đúng như kết quả mong đợi | **Pass** |
| `V2-342-BB-05` | Phân hoạch | action: P1 ("update"); object: P1; method: P1 ("POST"); POST["form"]: P2 ("team") | self.object tồn tại | action="update", POST={"form": "team"} | Trả về TeamInviteForm(None, prefix="invite") | Đúng như kết quả mong đợi | **Pass** |
