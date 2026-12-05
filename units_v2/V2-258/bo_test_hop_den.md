# Bộ kiểm thử Hộp đen hợp nhất — V2-258 (`ActionsColumn.__init__`)

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_258_ActionsColumn___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `actions` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lượng khóa trong `actions`: 0 (biên dưới), 1 (cận biên dưới), 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `kwargs (exclude_from_export)`, ``kwargs` (`exclude_from_export`)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `actions` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: dict rỗng {} → self.actions = {}; P2: dict có khóa thuộc default_actions → gộp bản sao mặc định với value; P3: dict có khóa mới không thuộc default_actions → lưu trực tiếp value | P4: None (giá trị mặc định trong signature nhưng gây AttributeError khi gọi actions.items()) | số lượng khóa trong `actions`: 0 (biên dưới), 1 (cận biên dưới), 2 |
| `kwargs (exclude_from_export)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: không truyền exclude_from_export → mặc định True; P2: truyền exclude_from_export=False → giữ nguyên False | không có | không có biên số – chỉ phân hoạch |
| ``kwargs` (`exclude_from_export`)` | int / số lượng phần tử | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-258-BB-01` | Phân hoạch | actions: P1; kwargs: P1 | ActionsColumn mặc định | ActionsColumn(actions={}) | col.orderable is False, col.exclude_from_export is True, col.actions == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-258-BB-02` | Phân hoạch | actions: P2; kwargs: P1 | default_actions có khóa "copy" | ActionsColumn(actions={"copy": {"url": "urls.custom", "icon": "link"}}) | col.actions["copy"] kế thừa thuộc tính của default_actions["copy"] và ghi đè url, icon; default_actions["copy"] gốc không bị sửa | Đúng như kết quả mong đợi | **Pass** |
| `V2-258-BB-03` | Phân hoạch | actions: P3; kwargs: P2 | default_actions không có khóa "archive" | ActionsColumn(actions={"archive": {"icon": "archive", "url": "urls.archive"}}, exclude_from_export=False) | col.exclude_from_export is False, col.orderable is False, col.actions == {"archive": {"icon": "archive", "url": "urls.archive"}} | Đúng như kết quả mong đợi | **Pass** |
| `V2-258-BB-04` | Phân hoạch | actions: P4 (None mặc định) | Không truyền actions | ActionsColumn() | Mong đợi khởi tạo col.actions == {}; thực tế ném AttributeError [NGHI LỖI: tham số mặc định actions=None nhưng không kiểm tra None trước khi gọi actions.items()] | XFAIL (NGHI LỖI: actions=None gây AttributeError) | **XFAIL** |
| `V2-258-BB-05` | Biên | len(actions) = 0 (biên dưới vòng lặp) | ActionsColumn mặc định | ActionsColumn(actions={}) | col.actions == {} và col.orderable is False | Đúng như kết quả mong đợi | **Pass** |
| `V2-258-BB-06` | Cận biên | len(actions) = 1 (cận biên dưới, 1 khóa) | ActionsColumn mặc định | ActionsColumn(actions={"send": {"url": "urls.mail"}}) | len(col.actions) == 1, col.actions["send"]["url"] == "urls.mail", giữ nguyên icon="envelope" từ default_actions | Đúng như kết quả mong đợi | **Pass** |
| `V2-258-BB-07` | Cận biên | len(actions) = 2 (vòng lặp 2 phần tử) | ActionsColumn mặc định | ActionsColumn(actions={"copy": {"color": "primary"}, "custom": {"icon": "star"}}) | len(col.actions) == 2, có cả khóa "copy" đã gộp và khóa "custom" mới | Đúng như kết quả mong đợi | **Pass** |
