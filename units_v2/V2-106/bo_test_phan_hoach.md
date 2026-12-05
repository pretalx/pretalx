# V2-106 · `get_all_plugins` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/plugins.py` (dòng 23–43)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_106_get_all_plugins.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``apps.get_app_configs()``, ``event``, ``settings.HIGHLIGHTED_PLUGINS``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``apps.get_app_configs()``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `event` | P1: `None`; P2: đối tượng `event` (truthy) | — | không có biên |
| `apps.get_app_configs()` | P1: rỗng `[]`; P2: app không có `PretalxPluginMeta`; P3: app có `PretalxPluginMeta` không có `is_available`; P4: app có `is_available(event)=True`; P5: app có `is_available(event)=False` | — | số app trong `get_app_configs()`: 0 (biên), 1, 2 (cận biên) |
| `settings.HIGHLIGHTED_PLUGINS` | P1: không chứa `app.name`; P2: chứa `app.name` | — | không có biên |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-106-BB-01 | `apps`: P1 (`[]`); `event`: P1 (`None`) | `HIGHLIGHTED_PLUGINS=[]` | `get_all_plugins()` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-106-BB-02 | `apps`: P2 (không có `PretalxPluginMeta`) | 1 app thường không có `PretalxPluginMeta` | `get_all_plugins()` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-106-BB-03 | `apps`: P3 (có `PretalxPluginMeta`); `HIGHLIGHTED_PLUGINS`: P1 & P2; `event`: P1 | 2 plugin: `"Zeta"` (highlighted) và `"Alpha"` (không highlighted) | `get_all_plugins(event=None)` | Trả về `[Zeta, Alpha]` (highlighted đứng trước); gán đúng `module`, `app`, `highlighted` | Đúng như kết quả mong đợi | Pass |
| V2-106-BB-04 | `event`: P2; `apps`: P4 (`is_available=True`) & P5 (`is_available=False`) | 2 plugin có `is_available`: `p_ok` trả về `True`, `p_no` trả về `False` | `get_all_plugins(event=ev)` | Chỉ trả về `[p_ok.PretalxPluginMeta]`, lọc bỏ `p_no` | Đúng như kết quả mong đợi | Pass |
| V2-106-BB-05 | `event`: P1 (`None`); `apps`: P5 (`is_available` trả về `False`) | Plugin có `is_available=lambda e: False` nhưng gọi `event=None` | `get_all_plugins(event=None)` | Không gọi `is_available`; vẫn trả về `[meta]` | Đúng như kết quả mong đợi | Pass |
