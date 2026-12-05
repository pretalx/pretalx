# Kiểm thử Hộp đen hợp nhất — V2-336 (`EventWizard.post`)

- **File nguồn:** `src/pretalx/orga/views/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_336_EventWizard_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.storage.get_step_data("localisation") và giá trị <prefix>-timezone | P1: dict có <prefix>-timezone là tên múi giờ hợp lệ (vd "Europe/Berlin"); P2: None, dict không có key, hoặc <prefix>-timezone rỗng "" | P3: <prefix>-timezone không hợp lệ gây KeyError (ZoneInfoNotFoundError) hoặc ValueError khi kích hoạt |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-336-BB-01` | Phân hoạch | storage["localisation"]: P1 (múi giờ hợp lệ) | get_form_prefix("localisation") trả "localisation", get_step_data("localisation") trả {"localisation-timezone": "Europe/Berlin"} | view.post(request) | Gọi timezone.activate("Europe/Berlin") và trả về kết quả super().post(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-336-BB-02` | Phân hoạch | storage["localisation"]: P3 (KeyError) | get_step_data("localisation") trả {"localisation-timezone": "Invalid/Zone"} khiến timezone.activate ném KeyError | view.post(request) | Nuốt KeyError, không ném ngoại lệ, trả về kết quả super().post(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-336-BB-03` | Phân hoạch | storage["localisation"]: P3 (ValueError) | get_step_data("localisation") trả {"localisation-timezone": "bad-tz"} khiến timezone.activate ném ValueError | view.post(request) | Nuốt ValueError, không ném ngoại lệ, trả về kết quả super().post(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-336-BB-04` | Phân hoạch | storage["localisation"]: P2 (None) | get_step_data("localisation") trả None | view.post(request) | Không gọi timezone.activate, trả về kết quả super().post(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-336-BB-05` | Phân hoạch | storage["localisation"]: P2 (chuỗi rỗng "") | get_step_data("localisation") trả {"localisation-timezone": ""} | view.post(request) | Không gọi timezone.activate, trả về kết quả super().post(request) | Đúng như kết quả mong đợi | **Pass** |
