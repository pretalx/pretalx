# Bộ kiểm thử Hộp đen hợp nhất — V2-106 (`get_all_plugins`)

- **File nguồn:** `src/pretalx/common/plugins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_106_get_all_plugins.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `apps.get_app_configs()` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số app trong `get_app_configs()`: 0 (biên), 1, 2 (cận biên).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `event`, `settings.HIGHLIGHTED_PLUGINS`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event` | int / miền có thứ tự | Norm (mặc định hợp lệ) | P1: None; P2: đối tượng event (truthy) | — | Không có biên số – chỉ phân hoạch |
| `apps.get_app_configs()` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng []; P2: app không có PretalxPluginMeta; P3: app có PretalxPluginMeta không có is_available; P4: app có is_available(event)=True; P5: app có is_available(event)=False | — | số app trong `get_app_configs()`: 0 (biên), 1, 2 (cận biên) |
| `settings.HIGHLIGHTED_PLUGINS` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: không chứa app.name; P2: chứa app.name | — | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-106-BB-01` | Phân hoạch | apps: P1 ([]); event: P1 (None) | HIGHLIGHTED_PLUGINS=[] | get_all_plugins() | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BB-02` | Phân hoạch | apps: P2 (không có PretalxPluginMeta) | 1 app thường không có PretalxPluginMeta | get_all_plugins() | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BB-03` | Phân hoạch | apps: P3 (có PretalxPluginMeta); HIGHLIGHTED_PLUGINS: P1 & P2; event: P1 | 2 plugin: 'Zeta' (highlighted) và 'Alpha' (không highlighted) | get_all_plugins(event=None) | Trả về [Zeta, Alpha] (highlighted đứng trước); gán đúng module, app, highlighted | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BB-04` | Phân hoạch | event: P2; apps: P4 (is_available=True) & P5 (is_available=False) | 2 plugin có is_available: p_ok trả về True, p_no trả về False | get_all_plugins(event=ev) | Chỉ trả về [p_ok.PretalxPluginMeta], lọc bỏ p_no | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BB-05` | Phân hoạch | event: P1 (None); apps: P5 (is_available trả về False) | Plugin có is_available=lambda e: False nhưng gọi event=None | get_all_plugins(event=None) | Không gọi is_available; vẫn trả về [meta] | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BVA-01` | Biên | len(app_configs) = 0 | apps.get_app_configs() trả về [] | get_all_plugins() | Vòng lặp 0 lần; trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BVA-02` | Cận biên | len(app_configs) = 1 | 1 plugin 'pretalx Alpha' | get_all_plugins() | Vòng lặp 1 lần; trả về [Alpha] | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BVA-03` | Cận biên | len(app_configs) = 2 | 2 plugin 'Beta' và 'pretalx Alpha' (cùng không highlighted) | get_all_plugins() | Vòng lặp 2 lần; sắp xếp trả về [pretalx Alpha, Beta] | Đúng như kết quả mong đợi | **Pass** |
