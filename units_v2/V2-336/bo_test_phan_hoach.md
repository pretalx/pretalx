# V2-336 · `EventWizard.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/event.py` (dòng 650–656)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_336_EventWizard_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.storage.get_step_data("localisation")` và giá trị `<prefix>-timezone``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.storage.get_step_data("localisation")` và giá trị `<prefix>-timezone` | P1: dict có `<prefix>-timezone` là tên múi giờ hợp lệ (vd `"Europe/Berlin"`); P2: `None`, dict không có key, hoặc `<prefix>-timezone` rỗng `""` | P3: `<prefix>-timezone` không hợp lệ gây `KeyError` (`ZoneInfoNotFoundError`) hoặc `ValueError` khi kích hoạt | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-336-BB-01 | `storage["localisation"]`: P1 (múi giờ hợp lệ) | `get_form_prefix("localisation")` trả `"localisation"`, `get_step_data("localisation")` trả `{"localisation-timezone": "Europe/Berlin"}` | `view.post(request)` | Gọi `timezone.activate("Europe/Berlin")` và trả về kết quả `super().post(request)` | Đúng như kết quả mong đợi | Pass |
| V2-336-BB-02 | `storage["localisation"]`: P3 (`KeyError`) | `get_step_data("localisation")` trả `{"localisation-timezone": "Invalid/Zone"}` khiến `timezone.activate` ném `KeyError` | `view.post(request)` | Nuốt `KeyError`, không ném ngoại lệ, trả về kết quả `super().post(request)` | Đúng như kết quả mong đợi | Pass |
| V2-336-BB-03 | `storage["localisation"]`: P3 (`ValueError`) | `get_step_data("localisation")` trả `{"localisation-timezone": "bad-tz"}` khiến `timezone.activate` ném `ValueError` | `view.post(request)` | Nuốt `ValueError`, không ném ngoại lệ, trả về kết quả `super().post(request)` | Đúng như kết quả mong đợi | Pass |
| V2-336-BB-04 | `storage["localisation"]`: P2 (`None`) | `get_step_data("localisation")` trả `None` | `view.post(request)` | Không gọi `timezone.activate`, trả về kết quả `super().post(request)` | Đúng như kết quả mong đợi | Pass |
| V2-336-BB-05 | `storage["localisation"]`: P2 (chuỗi rỗng `""`) | `get_step_data("localisation")` trả `{"localisation-timezone": ""}` | `view.post(request)` | Không gọi `timezone.activate`, trả về kết quả `super().post(request)` | Đúng như kết quả mong đợi | Pass |
