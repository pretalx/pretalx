"""V2-076 (should_block_access) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `sa[0]` (chuỗi địa chỉ IP) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

import pytest

from pretalx.common.ssrf import should_block_access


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
