# V2-057 · `EventPluginSignal.send_robust` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/signals.py` (dòng 91–125)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_057_EventPluginSignal_send_robust.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.receivers` & `sender_receivers_cache``, ``sender``, ``app_cache``, `Trạng thái receiver (`_is_active` & kết quả)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.receivers` & `sender_receivers_cache``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `sender` | P1: thực thể `Event`; P2: `None` | P3: đối tượng khác không phải `Event` (vd `"not-event"`) → `ValueError` | không có biên |
| `self.receivers` & `sender_receivers_cache` | P1: `receivers` rỗng hoặc cache là `NO_RECEIVERS` → `[]`; P2: có receiver | — | số lượng live receiver: 0, 1, 2 |
| `app_cache` | P1: rỗng → gọi `_populate_app_cache()`; P2: đã có dữ liệu → không gọi lại | — | không có biên |
| Trạng thái receiver (`_is_active` & kết quả) | P1: active, trả giá trị bình thường; P2: active, ném `Exception` (trả về `(receiver, err)`); P3: inactive (bỏ qua) | — | — |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-057-BB-01 | sender: P3 | — | `sender="not-an-event"` | Ném `ValueError("Sender needs to be an event.")` | Đúng như kết quả mong đợi | Pass |
| V2-057-BB-02 | sender: P1; receivers: P1 | `self.receivers=[]` | `sender=event` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-057-BB-03 | sender: P1; receivers: P1 (NO_RECEIVERS) | `self.receivers=[r]`, `cache[event] is NO_RECEIVERS` | `sender=event` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-057-BB-04 | sender: P1; app_cache: P1; receiver: P1+P2+P3 | `app_cache={}`, 3 receiver: active OK (`b_fn`), active raise (`a_fn`), inactive (`c_fn`) | `sender=event, x=1` | Gọi `_populate_app_cache()`, trả về `[(a_fn, RuntimeError), (b_fn, "ok")]` (sắp xếp theo module, tên; bỏ qua `c_fn`) | Đúng như kết quả mong đợi | Pass |
| V2-057-BB-05 | sender: P2 (`None`); app_cache: P2 | `app_cache={"k": "v"}`, 1 receiver active | `sender=None` | Không gọi `_populate_app_cache()`, trả về `[(r, "res")]` | Đúng như kết quả mong đợi | Pass |
