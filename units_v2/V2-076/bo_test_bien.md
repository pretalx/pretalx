# V2-076 · `should_block_access` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/ssrf.py` (dòng 30–46)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_076_should_block_access.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-076-BB-09 | Cận biên | CGNAT min-1: `100.63.255.255` (ngoài `100.64.0.0/10`, P6) | Không | `should_block_access(("100.63.255.255", 80))` | `(False, None)` | Đúng như kết quả mong đợi | Pass |
| V2-076-BB-10 | Biên | CGNAT min: `100.64.0.0` (đầu dải `100.64.0.0/10`, P5) | Không | `should_block_access(("100.64.0.0", 80))` | `(True, "Request to RFC 6598 address 100.64.0.0 blocked")` | Đúng như kết quả mong đợi | Pass |
| V2-076-BB-11 | Biên | CGNAT max: `100.127.255.255` (cuối dải `100.64.0.0/10`, P5) | Không | `should_block_access(("100.127.255.255", 80))` | `(True, "Request to RFC 6598 address 100.127.255.255 blocked")` | Đúng như kết quả mong đợi | Pass |
| V2-076-BB-12 | Cận biên | CGNAT max+1: `100.128.0.0` (ngoài `100.64.0.0/10`, P6) | Không | `should_block_access(("100.128.0.0", 80))` | `(False, None)` | Đúng như kết quả mong đợi | Pass |
| V2-076-BB-13 | Cận biên | Multicast min-1: `223.255.255.255` (Public, P6) | Không | `should_block_access(("223.255.255.255", 80))` | `(False, None)` | Đúng như kết quả mong đợi | Pass |
| V2-076-BB-14 | Biên | Multicast min: `224.0.0.0` (đầu dải multicast, P1) | Không | `should_block_access(("224.0.0.0", 80))` | `(True, "Request to multicast address 224.0.0.0 blocked")` | Đúng như kết quả mong đợi | Pass |
