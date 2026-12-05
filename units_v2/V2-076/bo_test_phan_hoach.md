# V2-076 · `should_block_access` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/ssrf.py` (dòng 30–46)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_076_should_block_access.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``sa[0]` (chuỗi địa chỉ IP)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``sa[0]` (chuỗi địa chỉ IP)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `sa[0]` (chuỗi địa chỉ IP) | P1: Multicast (vd `224.0.0.1`); P2: Loopback (vd `127.0.0.1`); P3: Link-local (vd `169.254.1.1`); P4: Private (vd `10.0.0.1`); P5: CGNAT RFC 6598 `100.64.0.0/10` (vd `100.64.0.1`); P6: Public (vd `8.8.8.8`, `2606:4700:4700::1111`) | P7: Chuỗi không phải IP hợp lệ (vd `"not-an-ip"`) → `ValueError` | CGNAT `100.64.0.0/10`: `100.63.255.255`, `100.64.0.0`, `100.127.255.255`, `100.128.0.0`; Multicast: `223.255.255.255`, `224.0.0.0` |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-076-BB-01 | `sa[0]`: P1 (Multicast) | Không | `should_block_access(("224.0.0.1", 80))` | `(True, "Request to multicast address 224.0.0.1 blocked")` | Đúng như kết quả mong đợi | Pass |
| V2-076-BB-02 | `sa[0]`: P2 (Loopback) | Không | `should_block_access(("127.0.0.1", 80))` | `(True, "Request to local address 127.0.0.1 blocked")` | Đúng như kết quả mong đợi | Pass |
| V2-076-BB-03 | `sa[0]`: P3 (Link-local) | Không | `should_block_access(("169.254.1.1", 80))` | `(True, "Request to local address 169.254.1.1 blocked")` | Đúng như kết quả mong đợi | Pass |
| V2-076-BB-04 | `sa[0]`: P4 (Private) | Không | `should_block_access(("10.0.0.1", 443))` | `(True, "Request to private address 10.0.0.1 blocked")` | Đúng như kết quả mong đợi | Pass |
| V2-076-BB-05 | `sa[0]`: P5 (CGNAT RFC 6598) | Không | `should_block_access(("100.64.0.1", 443))` | `(True, "Request to RFC 6598 address 100.64.0.1 blocked")` | Đúng như kết quả mong đợi | Pass |
| V2-076-BB-06 | `sa[0]`: P6 (Public IPv4) | Không | `should_block_access(("8.8.8.8", 443))` | `(False, None)` | Đúng như kết quả mong đợi | Pass |
| V2-076-BB-07 | `sa[0]`: P6 (Public IPv6) | Không | `should_block_access(("2606:4700:4700::1111", 443))` | `(False, None)` | Đúng như kết quả mong đợi | Pass |
| V2-076-BB-08 | `sa[0]`: P7 (IP không hợp lệ) | Không | `should_block_access(("not-an-ip", 80))` | Ném `ValueError` | Đúng như kết quả mong đợi | Pass |
