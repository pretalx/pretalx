# Bộ kiểm thử Hộp đen hợp nhất — V2-062 (`apply_plugin_changes`)

- **File nguồn:** `src/pretalx/event/domain/plugins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_062_apply_plugin_changes.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `event.plugin_list` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số plugin bị gỡ (plugins_active - target): 0, 1, 2.
  - `modules` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử modules: 0, 1, 2; số plugin cài mới (target - plugins_active): 0, 1, 2.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event.plugin_list` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng; P2: chứa plugin khả dụng; P3: chứa plugin không còn trong available | - | số plugin bị gỡ (plugins_active - target): 0, 1, 2 |
| `modules` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: không thay đổi so với plugin_list; P2: thêm plugin mới khả dụng (có/không có hook installed); P3: gỡ plugin đang bật (có/không có hook uninstalled); P4: chứa module không tồn tại trong available và không active → bị bỏ qua | - | số phần tử modules: 0, 1, 2; số plugin cài mới (target - plugins_active): 0, 1, 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-062-BB-01` | Phân hoạch | event.plugin_list: P2; modules: P1 | plugin_list=['p1'], available={p1} | modules=['p1'] | Trả về None, không gọi installed/uninstalled, không gọi event.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-02` | Phân hoạch | event.plugin_list: P1; modules: P2 (có hook installed) | plugin_list=[], available={p1(installed)} | modules=['p1'] | Gọi p1.app.installed(event), event.plugins='p1', gọi event.save(update_fields=['plugins']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-03` | Phân hoạch | event.plugin_list: P1; modules: P2 (không có hook installed) | plugin_list=[], available={p_no_hook} | modules=['p_no_hook'] | Không lỗi, event.plugins='p_no_hook', gọi event.save(update_fields=['plugins']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-04` | Phân hoạch | event.plugin_list: P2; modules: P3 (có hook uninstalled) | plugin_list=['p1'], available={p1(uninstalled)} | modules=[] | Gọi p1.app.uninstalled(event), event.plugins='', gọi event.save(update_fields=['plugins']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-05` | Phân hoạch | event.plugin_list: P3; modules: P3 (gỡ plugin không còn trong available) | plugin_list=['legacy'], available={p1} | modules=[] | Không lỗi, event.plugins='', gọi event.save(update_fields=['plugins']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-06` | Phân hoạch | event.plugin_list: P2; modules: P4 (chứa module không hợp lệ) | plugin_list=['p1'], available={p1} | modules=['p1', 'unknown'] | 'unknown' bị lọc bỏ, target==plugins_active, không gọi event.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-07` | Biên | len(modules) == 0, cài mới 0, gỡ 0 (plugin_list rỗng) | plugin_list=[], available={p1, p2} | modules=[] | Trả về sớm, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-08` | Cận biên | len(modules) == 1, cài mới 1 plugin (vòng lặp install 1 lần) | plugin_list=[], available={p1, p2} | modules=['p1'] | Gọi p1.installed(event) 1 lần, lưu 'p1' | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-09` | Cận biên | len(modules) == 2, cài mới 2 plugin (vòng lặp install 2 lần) | plugin_list=[], available={p1, p2} | modules=['p1', 'p2'] | Gọi p1.installed và p2.installed, lưu đủ 2 plugin | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-10` | Cận biên | Gỡ 2 plugin cùng lúc (vòng lặp uninstall 2 lần) | plugin_list=['p1', 'p2'], available={p1, p2} | modules=[] | Gọi p1.uninstalled và p2.uninstalled, event.plugins='' | Đúng như kết quả mong đợi | **Pass** |
