# V2-149 · `log_settings_changes` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/log.py` (dòng 178–190)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_149_log_settings_changes.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `Trạng thái `custom_css` trước/sau `yield``, ``force` & kết quả `obj.log_action``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Trạng thái `custom_css` trước/sau `yield` | P1: `old_data.get("custom_css") == new_data.get("custom_css")` → không gọi `custom_css_text`; P2: khác nhau → thay cả hai bằng `custom_css_text(...)` | — | không có biên số |
| `force` & kết quả `obj.log_action` | P1: `force=False`, `log=None` → chỉ gọi `log_action` 1 lần; P2: `force=True`, `log` truthy → chỉ gọi `log_action` 1 lần; P3: `force=True`, `log=None` → gọi `log_action` lần 2 không có `old_data/new_data` | — | kiểu `bool` – không có biên |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-149-BB-01 | `custom_css`: P1 (không đổi); `force/log`: P1 (`force=False, log=None`) | `old_data={"a": 1}`, `new_data={"a": 2}`, `log_action` trả về `None` | `with log_settings_changes(obj, "act", person=u): pass` | Không gọi `custom_css_text`; gọi `obj.log_action` đúng 1 lần với `old_data`, `new_data`, `orga=True` | Đúng như kết quả mong đợi | Pass |
| V2-149-BB-02 | `custom_css`: P2 (thay đổi); `force/log`: P2 (`force=True, log=truthy`) | `old_data={"custom_css": "a.css"}`, `new_data={"custom_css": "b.css"}`, `log_action` trả về đối tượng log | `with log_settings_changes(obj, "act", person=u, forms=(f1,), force=True): pass` | Gọi `custom_css_text` cho `old_obj.custom_css` và `obj.custom_css`; gọi `log_action` đúng 1 lần với dữ liệu CSS đã chuyển đổi | Đúng như kết quả mong đợi | Pass |
| V2-149-BB-03 | `custom_css`: P1 (không đổi); `force/log`: P3 (`force=True, log=None`) | `old_data == new_data`, `log_action` trả về `None` | `with log_settings_changes(obj, "act", person=u, force=True): pass` | Gọi `obj.log_action` 2 lần: lần 1 có `old_data/new_data`, lần 2 chỉ có `(action, person=u, orga=True)` | Đúng như kết quả mong đợi | Pass |
