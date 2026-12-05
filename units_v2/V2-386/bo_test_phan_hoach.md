# V2-386 · `Question.icon_url` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/question.py` (dòng 337–341)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_386_Question_icon_url.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.show_icon``, ``self.event.slug``, ``self.pk``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.show_icon` | P1: `True` (hiển thị icon); P2: `False` (ẩn icon) | | không có biên số – chỉ phân hoạch (`bool`) |
| `self.event.slug` | P1: slug hợp lệ (vd. `"demo"`) | | không có biên số – chỉ phân hoạch |
| `self.pk` | P1: khóa chính nguyên dương (vd. `42`) | | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-386-BB-01 | `show_icon`: P1; `slug`: P1; `pk`: P1 | `event.slug="demo"`, `pk=42` | `Question.icon_url.func(q)` với `show_icon=True` | URL trả về bởi `reverse("api:question-icon", kwargs={"event": "demo", "pk": 42})` | Đúng như kết quả mong đợi | Pass |
| V2-386-BB-02 | `show_icon`: P2; `slug`: P1; `pk`: P1 | `event.slug="demo"`, `pk=42` | `Question.icon_url.func(q)` với `show_icon=False` | `None`, không gọi `reverse` | Đúng như kết quả mong đợi | Pass |
