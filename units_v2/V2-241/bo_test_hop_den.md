# Bộ kiểm thử Hộp đen hợp nhất — V2-241 (`AvailabilitiesField.__init__`)

- **File nguồn:** `src/pretalx/common/forms/fields.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_241_AvailabilitiesField___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `event`, `instance`, `kwargs['initial']`, `kwargs['help_text']`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng truthy; P2: None | không có | không có biên số – kiểm tra truthy/None |
| `instance` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng truthy; P2: None | không có | không có biên số – kiểm tra truthy/None |
| `kwargs['initial']` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: không truyền (tự serialize nếu đủ event & instance); P2: có truyền sẵn (giữ nguyên) | không có | không có biên số – chỉ phân hoạch |
| `kwargs['help_text']` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: không truyền (mặc định default_help_text); P2: truyền chuỗi tùy chỉnh (giữ nguyên) | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-241-BB-01` | Phân hoạch | event: P1; instance: P1; initial: P1; help_text: P1 | _serialize trả về '{"availabilities": []}' | AvailabilitiesField(event=ev, instance=inst, resolution='15m') | Gọi _serialize(ev, inst) gán vào initial, help_text == default_help_text, added_help_text == default_help_text, lưu event/instance/resolution | Đúng như kết quả mong đợi | **Pass** |
| `V2-241-BB-02` | Phân hoạch | event: P1; instance: P1; initial: P2; help_text: P2 | Truyền sẵn initial='custom', help_text='My help' | AvailabilitiesField(event=ev, instance=inst, initial='custom', help_text='My help') | Không gọi _serialize, giữ initial == 'custom' và help_text == 'My help' | Đúng như kết quả mong đợi | **Pass** |
| `V2-241-BB-03` | Phân hoạch | event: P2 (None); instance: P1; initial: P1 | event=None | AvailabilitiesField(event=None, instance=inst) | Không gọi _serialize, initial là None | Đúng như kết quả mong đợi | **Pass** |
| `V2-241-BB-04` | Phân hoạch | event: P1; instance: P2 (None); initial: P1 | instance=None | AvailabilitiesField(event=ev, instance=None) | Không gọi _serialize, initial là None | Đúng như kết quả mong đợi | **Pass** |
