# Bộ kiểm thử Hộp đen hợp nhất — V2-336 (`EventWizard.post`)

- **File nguồn:** `src/pretalx/orga/views/event.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_336_EventWizard_post.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.storage.get_step_data("localisation") và giá trị <prefix>-timezone`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.storage.get_step_data("localisation") và giá trị <prefix>-timezone` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: dict có <prefix>-timezone là tên múi giờ hợp lệ (vd "Europe/Berlin"); P2: None, dict không có key, hoặc <prefix>-timezone rỗng "" | P3: <prefix>-timezone không hợp lệ gây KeyError (ZoneInfoNotFoundError) hoặc ValueError khi kích hoạt | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-336-BB-01` | Phân hoạch | storage["localisation"]: P1 (múi giờ hợp lệ) | get_form_prefix("localisation") trả "localisation", get_step_data("localisation") trả {"localisation-timezone": "Europe/Berlin"} | view.post(request) | Gọi timezone.activate("Europe/Berlin") và trả về kết quả super().post(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-336-BB-02` | Phân hoạch | storage["localisation"]: P3 (KeyError) | get_step_data("localisation") trả {"localisation-timezone": "Invalid/Zone"} khiến timezone.activate ném KeyError | view.post(request) | Nuốt KeyError, không ném ngoại lệ, trả về kết quả super().post(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-336-BB-03` | Phân hoạch | storage["localisation"]: P3 (ValueError) | get_step_data("localisation") trả {"localisation-timezone": "bad-tz"} khiến timezone.activate ném ValueError | view.post(request) | Nuốt ValueError, không ném ngoại lệ, trả về kết quả super().post(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-336-BB-04` | Phân hoạch | storage["localisation"]: P2 (None) | get_step_data("localisation") trả None | view.post(request) | Không gọi timezone.activate, trả về kết quả super().post(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-336-BB-05` | Phân hoạch | storage["localisation"]: P2 (chuỗi rỗng "") | get_step_data("localisation") trả {"localisation-timezone": ""} | view.post(request) | Không gọi timezone.activate, trả về kết quả super().post(request) | Đúng như kết quả mong đợi | **Pass** |
