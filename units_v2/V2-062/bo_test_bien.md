# V2-062 · `apply_plugin_changes` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/domain/plugins.py` (dòng 7–23)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_062_apply_plugin_changes.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `event.plugin_list`, `modules`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `event.plugin_list` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số plugin bị gỡ (plugins_active - target): 0, 1, 2 | Xét biên mạnh (OFAT) |
| `modules` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử modules: 0, 1, 2; số plugin cài mới (target - plugins_active): 0, 1, 2 | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-062-BB-07 | Biên | len(modules) == 0, cài mới 0, gỡ 0 (plugin_list rỗng) | plugin_list=[], available={p1, p2} | modules=[] | Trả về sớm, không gọi save() | Đúng như kết quả mong đợi | Pass |
| V2-062-BB-08 | Cận biên | len(modules) == 1, cài mới 1 plugin (vòng lặp install 1 lần) | plugin_list=[], available={p1, p2} | modules=['p1'] | Gọi p1.installed(event) 1 lần, lưu 'p1' | Đúng như kết quả mong đợi | Pass |
| V2-062-BB-09 | Cận biên | len(modules) == 2, cài mới 2 plugin (vòng lặp install 2 lần) | plugin_list=[], available={p1, p2} | modules=['p1', 'p2'] | Gọi p1.installed và p2.installed, lưu đủ 2 plugin | Đúng như kết quả mong đợi | Pass |
| V2-062-BB-10 | Cận biên | Gỡ 2 plugin cùng lúc (vòng lặp uninstall 2 lần) | plugin_list=['p1', 'p2'], available={p1, p2} | modules=[] | Gọi p1.uninstalled và p2.uninstalled, event.plugins='' | Đúng như kết quả mong đợi | Pass |
