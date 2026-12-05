# V2-124 · `SpeakerProfile.compute_guid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/models/profile.py` (dòng 191–205)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_124_SpeakerProfile_compute_guid.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.user_id` & `self.user.code``, ``self.code``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.user_id` & `self.user.code` | P1: `user_id` truthy và `user.code` khác rỗng → prefix `"user"`; P2: `user_id` truthy nhưng `user.code` rỗng/`None` → fallback sang `self.code`; P3: `user_id` là `None`/falsy → dùng `self.code` | — | không có biên số – chỉ phân hoạch |
| `self.code` | P1: chuỗi khác rỗng → prefix `"speaker"` (khi không có `user.code`); P2: rỗng `""` hoặc `None` → trả về `None` nếu không có `user.code` | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-124-BB-01 | user_id & user.code: P1; self.code: P1 | `instance_id = UUID(...)` | `user_id=1`, `user.code="USR1"`, `code="SPK1"` | `str(uuid5(instance_id, "user:USR1"))` | Đúng như kết quả mong đợi | Pass |
| V2-124-BB-02 | user_id & user.code: P2; self.code: P1 | `instance_id = UUID(...)` | `user_id=1`, `user.code=""`, `code="SPK1"` | `str(uuid5(instance_id, "speaker:SPK1"))` | Đúng như kết quả mong đợi | Pass |
| V2-124-BB-03 | user_id & user.code: P3; self.code: P1 | `instance_id = UUID(...)` | `user_id=None`, `user=None`, `code="SPK2"` | `str(uuid5(instance_id, "speaker:SPK2"))` | Đúng như kết quả mong đợi | Pass |
| V2-124-BB-04 | user_id & user.code: P3; self.code: P2 | `instance_id = UUID(...)` | `user_id=None`, `user=None`, `code=""` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-124-BB-05 | user_id & user.code: P2; self.code: P2 | `instance_id = UUID(...)` | `user_id=5`, `user.code=None`, `code=None` | `None` | Đúng như kết quả mong đợi | Pass |
