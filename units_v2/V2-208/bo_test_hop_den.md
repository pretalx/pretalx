# Kiểm thử Hộp đen hợp nhất — V2-208 (`is_public_and_versioned`)

- **File nguồn:** `src/pretalx/agenda/views/widget.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_208_is_public_and_versioned.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Version | P1: "wip" (→ False); P2: chuỗi khác rỗng != "wip" (VD "v1"); P3: None hoặc "" (fallback sang request.GET.get("v")) | không có |
| Request.GET["v"] | P1: "wip" (→ False khi version falsy); P2: giá trị khác hoặc không có khóa "v" | không có |
| Request.event (trạng thái is_widget_visible) | P1: widget hiển thị công khai (True); P2: widget không hiển thị (False) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-208-BB-01` | Phân hoạch | version: P1 | stub is_widget_visible trả về True | is_public_and_versioned(req(GET={}), event, version="wip") | Trả về False, không gọi is_widget_visible | Đúng như kết quả mong đợi | **Pass** |
| `V2-208-BB-02` | Phân hoạch | version: P3; request.GET["v"]: P1 | stub is_widget_visible trả về True | is_public_and_versioned(req(GET={"v": "wip"}), event, version=None) | Trả về False, không gọi is_widget_visible | Đúng như kết quả mong đợi | **Pass** |
| `V2-208-BB-03` | Phân hoạch | version: P2; request.event: P1 | stub is_widget_visible trả về True | is_public_and_versioned(req(GET={"v": "wip"}), event, version="v1") | version ưu tiên hơn GET["v"]; gọi is_widget_visible(None, req.event) và trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-208-BB-04` | Phân hoạch | version: P3; request.GET["v"]: P2; request.event: P2 | stub is_widget_visible trả về False | is_public_and_versioned(req(GET={}), event, version="") | Gọi is_widget_visible(None, req.event) và trả về False | Đúng như kết quả mong đợi | **Pass** |
