# V2-165 · `OrgaCRUDView.get_reverse_kwargs` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 796–802)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_165_OrgaCRUDView_get_reverse_kwargs.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.event``, ``self.organiser``, ``*args, **kwargs``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.event` | P1: có đối tượng `event` (khác `None`, có `.slug`) → thêm `result["event"] = self.event.slug`; P2: `None` → kiểm tra `self.organiser` | không có | không có biên số – chỉ phân hoạch |
| `self.organiser` | P1: có đối tượng `organiser` (khác `None`, có `.slug`) → thêm `result["organiser"] = self.organiser.slug` khi `self.event` là `None`; P2: `None` → không thêm khóa | không có | không có biên số – chỉ phân hoạch |
| `*args, **kwargs` | P1: không truyền tham số phụ; P2: có tham số phụ truyền tiếp cho `super().get_reverse_kwargs` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-165-BB-01 | `self.event`: P1; `self.organiser`: P2; `*args, **kwargs`: P1 | `super().get_reverse_kwargs()` trả về `{"pk": 1}` | `self.event = SimpleNamespace(slug="conf2026")`, `self.organiser = None`, `get_reverse_kwargs()` | `{"pk": 1, "event": "conf2026"}` | Đúng như kết quả mong đợi | Pass |
| V2-165-BB-02 | `self.event`: P1; `self.organiser`: P1; `*args, **kwargs`: P2 | `super().get_reverse_kwargs(*args, **kwargs)` trả về `{"pk": 2}` | `self.event = SimpleNamespace(slug="conf2026")`, `self.organiser = SimpleNamespace(slug="org1")`, `get_reverse_kwargs("a", extra=1)` | `{"pk": 2, "event": "conf2026"}` (không có `"organiser"`, chuyển tiếp `("a",)` và `{"extra": 1}` cho `super()`) | Đúng như kết quả mong đợi | Pass |
| V2-165-BB-03 | `self.event`: P2; `self.organiser`: P1; `*args, **kwargs`: P1 | `super().get_reverse_kwargs()` trả về `{"pk": 3}` | `self.event = None`, `self.organiser = SimpleNamespace(slug="org1")`, `get_reverse_kwargs()` | `{"pk": 3, "organiser": "org1"}` | Đúng như kết quả mong đợi | Pass |
| V2-165-BB-04 | `self.event`: P2; `self.organiser`: P2; `*args, **kwargs`: P1 | `super().get_reverse_kwargs()` trả về `{"pk": 4}` | `self.event = None`, `self.organiser = None`, `get_reverse_kwargs()` | `{"pk": 4}` (không có `"event"` hay `"organiser"`) | Đúng như kết quả mong đợi | Pass |
