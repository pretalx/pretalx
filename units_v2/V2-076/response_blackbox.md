# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-076` (`should_block_access`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/ssrf.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_076_should_block_access.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Địa chỉ IPv4 đầu vào (`sa[0]`) | Số nguyên 32-bit địa chỉ IPv4 (bước nhảy 1 địa chỉ) | 8.8.8.8 | CGNAT 100.64.0.0/10: 100.63.255.255, 100.64.0.0, 100.64.0.1, 100.127.255.254, 100.127.255.255, 100.128.0.0; Multicast: 223.255.255.255, 224.0.0.0, 224.0.0.1 |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Địa chỉ IP đầu vào (`sa[0]`) | P1: Multicast (vd 224.0.0.1); P2: Loopback (vd 127.0.0.1); P3: Link-local (vd 169.254.1.1); P4: Private (vd 10.0.0.1); P5: CGNAT RFC 6598 100.64.0.0/10 (vd 100.64.0.1); P6: Public (vd 8.8.8.8, 2606:4700:4700::1111) | P7: Chuỗi không phải IP hợp lệ (vd "not-an-ip") → ValueError |

## 3. Bảng Test Case Hộp đen hợp nhất (15 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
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
| `V2-076-BB-15` | Cận biên | CGNAT max-1: 100.127.255.254 (trong 100.64.0.0/10, P5) | Không | should_block_access(("100.127.255.254", 80)) | (True, "Request to RFC 6598 address 100.127.255.254 blocked") | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_076_should_block_access.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_076_should_block_access.py
"""V2-076 (should_block_access) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): sa[0] (chuỗi địa chỉ IP), `sa[0]` (chuỗi địa chỉ IP)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest
from pretalx.common.ssrf import should_block_access

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_V2_076_BB_01_multicast():
    assert should_block_access(("224.0.0.1", 80)) == (
        True,
        "Request to multicast address 224.0.0.1 blocked",
    )

def test_V2_076_BB_02_loopback():
    assert should_block_access(("127.0.0.1", 80)) == (
        True,
        "Request to local address 127.0.0.1 blocked",
    )

def test_V2_076_BB_03_link_local():
    assert should_block_access(("169.254.1.1", 80)) == (
        True,
        "Request to local address 169.254.1.1 blocked",
    )

def test_V2_076_BB_04_private():
    assert should_block_access(("10.0.0.1", 443)) == (
        True,
        "Request to private address 10.0.0.1 blocked",
    )

def test_V2_076_BB_05_cgnat():
    assert should_block_access(("100.64.0.1", 443)) == (
        True,
        "Request to RFC 6598 address 100.64.0.1 blocked",
    )

def test_V2_076_BB_06_public_ipv4():
    assert should_block_access(("8.8.8.8", 443)) == (False, None)

def test_V2_076_BB_07_public_ipv6():
    assert should_block_access(("2606:4700:4700::1111", 443)) == (False, None)

def test_V2_076_BB_08_invalid_ip_raises():
    with pytest.raises(ValueError):
        should_block_access(("not-an-ip", 80))

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_076_BB_09_cgnat_below_min():
    assert should_block_access(("100.63.255.255", 80)) == (False, None)

def test_V2_076_BB_10_cgnat_min():
    assert should_block_access(("100.64.0.0", 80)) == (
        True,
        "Request to RFC 6598 address 100.64.0.0 blocked",
    )

def test_V2_076_BB_11_cgnat_max():
    assert should_block_access(("100.127.255.255", 80)) == (
        True,
        "Request to RFC 6598 address 100.127.255.255 blocked",
    )

def test_V2_076_BB_12_cgnat_above_max():
    assert should_block_access(("100.128.0.0", 80)) == (False, None)

def test_V2_076_BB_13_multicast_below_min():
    assert should_block_access(("223.255.255.255", 80)) == (False, None)

def test_V2_076_BB_14_multicast_min():
    assert should_block_access(("224.0.0.0", 80)) == (
        True,
        "Request to multicast address 224.0.0.0 blocked",
    )

def test_V2_076_BB_15_cgnat_below_max():
    assert should_block_access(("100.127.255.254", 80)) == (
        True,
        "Request to RFC 6598 address 100.127.255.254 blocked",
    )
```
