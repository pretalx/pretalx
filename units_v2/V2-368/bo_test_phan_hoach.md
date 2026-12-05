# V2-368 · `SpeakerProfile.get_display_name` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/models/profile.py` (dòng 167–171)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_368_SpeakerProfile_get_display_name.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.name``, ``self.user` / `self.user.name``, ``allow_empty``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.name``, ``self.user` / `self.user.name``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.name` | P1: chuỗi không rỗng (độ dài ≥ 1) → ưu tiên trả về; P2: chuỗi rỗng `""` hoặc `None` → dự phòng sang `self.user.name` | — | độ dài `self.name`: 0 (`""`) vs 1 (`"A"`) |
| `self.user` / `self.user.name` | P1: `self.user` có và `self.user.name` không rỗng; P2: `self.user` là `None` hoặc `self.user.name` rỗng/`None` | — | độ dài `self.user.name`: 0 (`""`) vs 1 (`"B"`) |
| `allow_empty` | P1: `False` (mặc định); P2: `True` | — (kiểu bool) | `bool` không có biên |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-368-BB-01 | self.name: P1; self.user: P1; allow_empty: P1 | — | `self.name="Alice"`, `self.user.name="Bob"`, `allow_empty=False` | Trả về `"Alice"` | Đúng như kết quả mong đợi | Pass |
| V2-368-BB-02 | self.name: P2; self.user: P1; allow_empty: P1 | — | `self.name=""`, `self.user.name="Bob"`, `allow_empty=False` | Trả về `"Bob"` | Đúng như kết quả mong đợi | Pass |
| V2-368-BB-03 | self.name: P2; self.user: P2 (`user=None`); allow_empty: P2 | — | `self.name=None`, `self.user=None`, `allow_empty=True` | Trả về `""` | Đúng như kết quả mong đợi | Pass |
| V2-368-BB-04 | self.name: P2; self.user: P2 (`user.name=""`); allow_empty: P1 | — | `self.name=""`, `self.user.name=""`, `allow_empty=False` | Trả về `"Unnamed speaker"` | Đúng như kết quả mong đợi | Pass |
| V2-368-BB-05 | self.name: P2; self.user: P2 (`user=None`); allow_empty: P1 | — | `self.name=None`, `self.user=None`, `allow_empty=False` | Trả về `"Unnamed speaker"` | Đúng như kết quả mong đợi | Pass |
