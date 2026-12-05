"""V2-076 (should_block_access) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `sa[0]` (chuỗi địa chỉ IP) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from pretalx.common.ssrf import should_block_access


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
