# V2-127 · `are_featured_submissions_visible` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/rules.py` (dòng 12–18)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_127_are_featured_submissions_visible.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``event.is_public``, ``event.get_feature_flag("show_featured")``, ``is_agenda_visible(user, event)` & `event.current_schedule``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `event.is_public` | P1: `True`; P2: `False` → trả về `False` | — | không có biên số – chỉ phân hoạch |
| `event.get_feature_flag("show_featured")` | P1: `"never"` → `False`; P2: `"always"` → `True` (khi `is_public=True`); P3: giá trị khác (vd `"pre_schedule"`) → phụ thuộc `is_agenda_visible` và `current_schedule` | — | không có biên số – chỉ phân hoạch |
| `is_agenda_visible(user, event)` & `event.current_schedule` | P1: `is_agenda_visible=False` → `True`; P2: `is_agenda_visible=True` và `current_schedule=None` → `True`; P3: `is_agenda_visible=True` và `current_schedule` truthy → `False` | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-127-BB-01 | is_public: P2; show_featured: P2 | `event.is_public=False`, `show_featured="always"` | `are_featured_submissions_visible(user, event)` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-127-BB-02 | is_public: P1; show_featured: P1 | `event.is_public=True`, `show_featured="never"` | `are_featured_submissions_visible(user, event)` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-127-BB-03 | is_public: P1; show_featured: P2 | `event.is_public=True`, `show_featured="always"` | `are_featured_submissions_visible(user, event)` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-127-BB-04 | is_public: P1; show_featured: P3; agenda/schedule: P1 | `show_featured="pre_schedule"`, `is_agenda_visible=False`, `current_schedule=obj` | `are_featured_submissions_visible(user, event)` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-127-BB-05 | is_public: P1; show_featured: P3; agenda/schedule: P2 | `show_featured="pre_schedule"`, `is_agenda_visible=True`, `current_schedule=None` | `are_featured_submissions_visible(user, event)` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-127-BB-06 | is_public: P1; show_featured: P3; agenda/schedule: P3 | `show_featured="pre_schedule"`, `is_agenda_visible=True`, `current_schedule=obj` | `are_featured_submissions_visible(user, event)` | `False` | Đúng như kết quả mong đợi | Pass |
