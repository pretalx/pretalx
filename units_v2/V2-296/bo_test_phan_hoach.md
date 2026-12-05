# V2-296 · `clean_cached_files` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/receivers.py` (dòng 31–37)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_296_clean_cached_files.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `Tập `CachedFile` hết hạn (`expires < now()`)`, ``sender``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`Tập `CachedFile` hết hạn (`expires < now()`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Tập `CachedFile` hết hạn (`expires < now()`) | P1: rỗng (0 tệp hết hạn) → không xóa tệp nào; P2: không rỗng (>= 1 tệp hết hạn) → gọi `cf.delete()` cho từng tệp | không có | số lượng tệp hết hạn trong vòng lặp: 0, 1, 2 |
| `sender` | P1: `None` hoặc đối tượng bất kỳ | không có | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-296-BB-01 | CachedFile hết hạn: P1; sender: P1 | Cố định `now() = 2026-06-01 12:00:00 UTC`; `CachedFile.objects.filter(expires__lt=fixed_now)` trả về `[]`; cache không khóa | `clean_cached_files(sender=None)` | Trả về `None`; `filter` được gọi với `expires__lt=fixed_now`; không gọi `delete()` | Đúng như kết quả mong đợi | Pass |
| V2-296-BB-02 | CachedFile hết hạn: P2; sender: P1 | Cố định `now() = 2026-06-01 12:00:00 UTC`; `CachedFile.objects.filter(expires__lt=fixed_now)` trả về `[cf1, cf2]`; cache không khóa | `clean_cached_files(sender=None)` | Trả về `None`; `cf1.delete()` và `cf2.delete()` đều được gọi đúng 1 lần | Đúng như kết quả mong đợi | Pass |
