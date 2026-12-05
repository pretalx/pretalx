# Bộ kiểm thử Hộp đen hợp nhất — V2-076 (`should_block_access`)

- **File nguồn:** `src/pretalx/common/ssrf.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_076_should_block_access.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `sa[0] (chuỗi địa chỉ IP)` — Kiểu/bước: `domain / object (phân hoạch)`, `nom`: `giá trị hợp lệ mặc định (xem Precondition)`, Biên & cận biên: CGNAT 100.64.0.0/10: 100.63.255.255, 100.64.0.0, 100.127.255.255, 100.128.0.0; Multicast: 223.255.255.255, 224.0.0.0.
  - ``sa[0]` (chuỗi địa chỉ IP)` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: CGNAT `100.64.0.0/10`: `100.63.255.255`, `100.64.0.0`, `100.127.255.255`, `100.128.0.0`; Multicast: `223.255.255.255`, `224.0.0.0`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `sa[0] (chuỗi địa chỉ IP)` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: Multicast (vd 224.0.0.1); P2: Loopback (vd 127.0.0.1); P3: Link-local (vd 169.254.1.1); P4: Private (vd 10.0.0.1); P5: CGNAT RFC 6598 100.64.0.0/10 (vd 100.64.0.1); P6: Public (vd 8.8.8.8, 2606:4700:4700::1111) | P7: Chuỗi không phải IP hợp lệ (vd "not-an-ip") → ValueError | CGNAT 100.64.0.0/10: 100.63.255.255, 100.64.0.0, 100.127.255.255, 100.128.0.0; Multicast: 223.255.255.255, 224.0.0.0 |
| ``sa[0]` (chuỗi địa chỉ IP)` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | CGNAT `100.64.0.0/10`: `100.63.255.255`, `100.64.0.0`, `100.127.255.255`, `100.128.0.0`; Multicast: `223.255.255.255`, `224.0.0.0` |

## 3. Bảng Test Case Hộp đen hợp nhất (14 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-076-BB-01` | Phân hoạch | sa[0]: P1 (Multicast) | Không | should_block_access(("224.0.0.1", 80)) | (True, "Request to multicast address 224.0.0.1 blocked") | Đúng như kết quả mong đợi | **Pass** |
| `V2-076-BB-02` | Phân hoạch | sa[0]: P2 (Loopback) | Không | should_block_access(("127.0.0.1", 80)) | (True, "Request to local address 127.0.0.1 blocked") | Đúng như kết quả mong đợi | **Pass** |
| `V2-076-BB-03` | Phân hoạch | sa[0]: P3 (Link-local) | Không | should_block_access(("169.254.1.1", 80)) | (True, "Request to local address 169.254.1.1 blocked") | Đúng như kết quả mong đợi | **Pass** |
| `V2-076-BB-04` | Phân hoạch | sa[0]: P4 (Private) | Không | should_block_access(("10.0.0.1", 443)) | (True, "Request to private address 10.0.0.1 blocked") | Đúng như kết quả mong đợi | **Pass** |
| `V2-076-BB-05` | Phân hoạch | sa[0]: P5 (CGNAT RFC 6598) | Không | should_block_access(("100.64.0.1", 443)) | (True, "Request to RFC 6598 address 100.64.0.1 blocked") | Đúng như kết quả mong đợi | **Pass** |
| `V2-076-BB-06` | Phân hoạch | sa[0]: P6 (Public IPv4) | Không | should_block_access(("8.8.8.8", 443)) | (False, None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-076-BB-07` | Phân hoạch | sa[0]: P6 (Public IPv6) | Không | should_block_access(("2606:4700:4700::1111", 443)) | (False, None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-076-BB-08` | Phân hoạch | sa[0]: P7 (IP không hợp lệ) | Không | should_block_access(("not-an-ip", 80)) | Ném ValueError | Đúng như kết quả mong đợi | **Pass** |
| `V2-076-BB-09` | Cận biên | CGNAT min-1: 100.63.255.255 (ngoài 100.64.0.0/10, P6) | Không | should_block_access(("100.63.255.255", 80)) | (False, None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-076-BB-10` | Biên | CGNAT min: 100.64.0.0 (đầu dải 100.64.0.0/10, P5) | Không | should_block_access(("100.64.0.0", 80)) | (True, "Request to RFC 6598 address 100.64.0.0 blocked") | Đúng như kết quả mong đợi | **Pass** |
| `V2-076-BB-11` | Biên | CGNAT max: 100.127.255.255 (cuối dải 100.64.0.0/10, P5) | Không | should_block_access(("100.127.255.255", 80)) | (True, "Request to RFC 6598 address 100.127.255.255 blocked") | Đúng như kết quả mong đợi | **Pass** |
| `V2-076-BB-12` | Cận biên | CGNAT max+1: 100.128.0.0 (ngoài 100.64.0.0/10, P6) | Không | should_block_access(("100.128.0.0", 80)) | (False, None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-076-BB-13` | Cận biên | Multicast min-1: 223.255.255.255 (Public, P6) | Không | should_block_access(("223.255.255.255", 80)) | (False, None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-076-BB-14` | Biên | Multicast min: 224.0.0.0 (đầu dải multicast, P1) | Không | should_block_access(("224.0.0.0", 80)) | (True, "Request to multicast address 224.0.0.0 blocked") | Đúng như kết quả mong đợi | **Pass** |
