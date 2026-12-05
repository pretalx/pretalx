# V2-062 · `apply_plugin_changes` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/domain/plugins.py` (dòng 7–23)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_062_apply_plugin_changes.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `event.plugin_list`, `modules`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`event.plugin_list`, `modules`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event.plugin_list | P1: rỗng; P2: chứa plugin khả dụng; P3: chứa plugin không còn trong available | - | số plugin bị gỡ (plugins_active - target): 0, 1, 2 |
| modules | P1: không thay đổi so với plugin_list; P2: thêm plugin mới khả dụng (có/không có hook installed); P3: gỡ plugin đang bật (có/không có hook uninstalled); P4: chứa module không tồn tại trong available và không active → bị bỏ qua | - | số phần tử modules: 0, 1, 2; số plugin cài mới (target - plugins_active): 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-062-BB-01 | event.plugin_list: P2; modules: P1 | plugin_list=['p1'], available={p1} | modules=['p1'] | Trả về None, không gọi installed/uninstalled, không gọi event.save() | Đúng như kết quả mong đợi | Pass |
| V2-062-BB-02 | event.plugin_list: P1; modules: P2 (có hook installed) | plugin_list=[], available={p1(installed)} | modules=['p1'] | Gọi p1.app.installed(event), event.plugins='p1', gọi event.save(update_fields=['plugins']) | Đúng như kết quả mong đợi | Pass |
| V2-062-BB-03 | event.plugin_list: P1; modules: P2 (không có hook installed) | plugin_list=[], available={p_no_hook} | modules=['p_no_hook'] | Không lỗi, event.plugins='p_no_hook', gọi event.save(update_fields=['plugins']) | Đúng như kết quả mong đợi | Pass |
| V2-062-BB-04 | event.plugin_list: P2; modules: P3 (có hook uninstalled) | plugin_list=['p1'], available={p1(uninstalled)} | modules=[] | Gọi p1.app.uninstalled(event), event.plugins='', gọi event.save(update_fields=['plugins']) | Đúng như kết quả mong đợi | Pass |
| V2-062-BB-05 | event.plugin_list: P3; modules: P3 (gỡ plugin không còn trong available) | plugin_list=['legacy'], available={p1} | modules=[] | Không lỗi, event.plugins='', gọi event.save(update_fields=['plugins']) | Đúng như kết quả mong đợi | Pass |
| V2-062-BB-06 | event.plugin_list: P2; modules: P4 (chứa module không hợp lệ) | plugin_list=['p1'], available={p1} | modules=['p1', 'unknown'] | 'unknown' bị lọc bỏ, target==plugins_active, không gọi event.save() | Đúng như kết quả mong đợi | Pass |
