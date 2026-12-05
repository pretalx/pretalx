from pretalx.common.ssrf import should_block_access


def test_V2_076_C2_branch_multicast_true():
    # Nhánh L37→L38 (Đúng)
    assert should_block_access(("224.0.0.1", 80)) == (
        True,
        "Request to multicast address 224.0.0.1 blocked",
    )


def test_V2_076_C2_branch_loopback_and_link_local_true():
    # Nhánh L37→L39 (Sai), L39→L40 (Đúng) cho cả is_loopback và is_link_local
    assert should_block_access(("127.0.0.1", 80)) == (
        True,
        "Request to local address 127.0.0.1 blocked",
    )
    assert should_block_access(("169.254.0.1", 80)) == (
        True,
        "Request to local address 169.254.0.1 blocked",
    )


def test_V2_076_C2_branch_private_true():
    # Nhánh L39→L41 (Sai), L41→L42 (Đúng)
    assert should_block_access(("192.168.1.1", 80)) == (
        True,
        "Request to private address 192.168.1.1 blocked",
    )


def test_V2_076_C2_branch_cgnat_true():
    # Nhánh L41→L43 (Sai), L43→L44 (Đúng)
    assert should_block_access(("100.64.0.1", 80)) == (
        True,
        "Request to RFC 6598 address 100.64.0.1 blocked",
    )


def test_V2_076_C2_branch_public_false():
    # Nhánh L43→L46 (Sai) + kiểm tra IPv4-mapped IPv6 expression ở L34-36
    assert should_block_access(("93.184.216.34", 80)) == (False, None)
    blocked, _ = should_block_access(("::ffff:100.64.0.1", 80))
    assert blocked is True
