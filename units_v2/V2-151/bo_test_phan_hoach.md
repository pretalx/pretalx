# V2-151 · `default_activitylog_object_link` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/log.py` (dòng 636–642)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_151_default_activitylog_object_link.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``activitylog.content_object``, ``(text, url, link_text)` từ `activitylog_object_parts``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `activitylog.content_object` | P1: `None`/falsy → trả về `None`; P2: truthy → gọi `activitylog_object_parts` | — | không có biên số |
| `(text, url, link_text)` từ `activitylog_object_parts` | P1: có `text` và có `url` → `"{text} <a href=\"{url}\">{link_text}</a>"`; P2: `text=""` và có `url` → `"<a href=\"{url}\">{link_text}</a>"`; P3: `url=""` và (`text` hoặc `link_text.strip()` không rỗng) → `f"{text} {link_text}".strip()`; P4: `text=""`, `url=""`, `link_text` rỗng/chỉ khoảng trắng → `None` | — | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-151-BB-01 | `content_object`: P1 (`None`) | `activitylog.content_object = None` | `default_activitylog_object_link(None, al)` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-151-BB-02 | `content_object`: P2; parts: P1 (có `text` và `url`) | `activitylog_object_parts` trả về `("Proposal", "/orga/sub/1", "My Talk")` | `default_activitylog_object_link(None, al)` | `'Proposal <a href="/orga/sub/1">My Talk</a>'` | Đúng như kết quả mong đợi | Pass |
| V2-151-BB-03 | `content_object`: P2; parts: P2 (`text=""`, có `url`) | `activitylog_object_parts` trả về `("", "/orga/u/1", "Alice")` | `default_activitylog_object_link(None, al)` | `'<a href="/orga/u/1">Alice</a>'` | Đúng như kết quả mong đợi | Pass |
| V2-151-BB-04 | `content_object`: P2; parts: P3 (`url=""`, có `text` và `link_text`) | `activitylog_object_parts` trả về `("Room", "", "Hall A")` | `default_activitylog_object_link(None, al)` | `"Room Hall A"` | Đúng như kết quả mong đợi | Pass |
| V2-151-BB-05 | `content_object`: P2; parts: P4 (`text=""`, `url=""`, `link_text="   "`) | `activitylog_object_parts` trả về `("", "", "   ")` | `default_activitylog_object_link(None, al)` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
