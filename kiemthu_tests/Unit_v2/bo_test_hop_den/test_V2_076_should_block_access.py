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
