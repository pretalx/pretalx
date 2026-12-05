# Bộ kiểm thử Hộp đen hợp nhất — V2-208 (`is_public_and_versioned`)

- **File nguồn:** `src/pretalx/agenda/views/widget.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_208_is_public_and_versioned.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `version`, `request.GET["v"]`, `request.event (trạng thái is_widget_visible)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `version` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: "wip" (→ False); P2: chuỗi khác rỗng != "wip" (VD "v1"); P3: None hoặc "" (fallback sang request.GET.get("v")) | không có | không có biên số – chỉ phân hoạch |
| `request.GET["v"]` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: "wip" (→ False khi version falsy); P2: giá trị khác hoặc không có khóa "v" | không có | không có biên số – chỉ phân hoạch |
| `request.event (trạng thái is_widget_visible)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: widget hiển thị công khai (True); P2: widget không hiển thị (False) | không có | không có biên số (kiểu bool) |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-208-BB-01` | Phân hoạch | version: P1 | stub is_widget_visible trả về True | is_public_and_versioned(req(GET={}), event, version="wip") | Trả về False, không gọi is_widget_visible | Đúng như kết quả mong đợi | **Pass** |
| `V2-208-BB-02` | Phân hoạch | version: P3; request.GET["v"]: P1 | stub is_widget_visible trả về True | is_public_and_versioned(req(GET={"v": "wip"}), event, version=None) | Trả về False, không gọi is_widget_visible | Đúng như kết quả mong đợi | **Pass** |
| `V2-208-BB-03` | Phân hoạch | version: P2; request.event: P1 | stub is_widget_visible trả về True | is_public_and_versioned(req(GET={"v": "wip"}), event, version="v1") | version ưu tiên hơn GET["v"]; gọi is_widget_visible(None, req.event) và trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-208-BB-04` | Phân hoạch | version: P3; request.GET["v"]: P2; request.event: P2 | stub is_widget_visible trả về False | is_public_and_versioned(req(GET={}), event, version="") | Gọi is_widget_visible(None, req.event) và trả về False | Đúng như kết quả mong đợi | **Pass** |
