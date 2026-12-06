# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-076` (`should_block_access`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/ssrf.py` (dòng 30–46)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_076_should_block_access.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-076-WB-01 | `START → 1 → 2 → EXIT` | L37→L38 (Đúng) |
| P2 | V2-076-WB-02 | `START → 1 → 3 → 4 → EXIT` | L37→L39 (Sai); L39→L40 (Đúng) |
| P3 | V2-076-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L37→L39 (Sai); L39→L41 (Sai); L41→L42 (Đúng) |
| P4 | V2-076-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → EXIT` | L37→L39 (Sai); L39→L41 (Sai); L41→L43 (Sai); L43→L44 (Đúng) |
| P5 | V2-076-WB-05 | `START → 1 → 3 → 5 → 7 → 8 → EXIT ; START → 1 → 3 → 5 → 7 → 9 → EXIT` | L37→L39 (Sai); L39→L41 (Sai); L41→L43 (Sai); L43→L44 (Đúng); L43→L46 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-076-WB-01 | P1 | `test_V2_076_C2_branch_multicast_true` | Gọi `test_V2_076_C2_branch_multicast_true` | assert should_block_access(('224.0.0.1', 80)) == (True, 'Request to multicast address 224.0.0.1 blocked') | L37→L38 (Đúng) | Pass |
| V2-076-WB-02 | P2 | `test_V2_076_C2_branch_loopback_and_link_local_true` | Gọi `test_V2_076_C2_branch_loopback_and_link_local_true` | assert should_block_access(('127.0.0.1', 80)) == (True, 'Request to local address 127.0.0.1 blocked'); assert should_block_access(('169.254.0.1', 80)) == (True, 'Request to local address 169.254.0.1 blocked') | L37→L39 (Sai); L39→L40 (Đúng) | Pass |
| V2-076-WB-03 | P3 | `test_V2_076_C2_branch_private_true` | Gọi `test_V2_076_C2_branch_private_true` | assert should_block_access(('192.168.1.1', 80)) == (True, 'Request to private address 192.168.1.1 blocked') | L37→L39 (Sai); L39→L41 (Sai); L41→L42 (Đúng) | Pass |
| V2-076-WB-04 | P4 | `test_V2_076_C2_branch_cgnat_true` | Gọi `test_V2_076_C2_branch_cgnat_true` | assert should_block_access(('100.64.0.1', 80)) == (True, 'Request to RFC 6598 address 100.64.0.1 blocked') | L37→L39 (Sai); L39→L41 (Sai); L41→L43 (Sai); L43→L44 (Đúng) | Pass |
| V2-076-WB-05 | P5 | `test_V2_076_C2_branch_public_false` | blocked, _ = should_block_access(('::ffff:100.64.0.1', 80)) | assert should_block_access(('93.184.216.34', 80)) == (False, None); assert blocked is True | L37→L39 (Sai); L39→L41 (Sai); L41→L43 (Sai); L43→L44 (Đúng); L43→L46 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_076_should_block_access.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_076_should_block_access.py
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
```
