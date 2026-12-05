# U355 · `expire_stale_mails_periodic` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/receivers.py` (dòng 15–20)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U355_expire_stale_mails_periodic.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| expire_stale_queued_mails() trả count | P1: 0; P2: >0 | - | count: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U355-BB-01 | expire_stale_queued_mails() trả count: P1 | mock expire_stale_queued_mails trả 0 | expire_stale_mails_periodic(sender=None) | Không log warning | Đúng như kết quả mong đợi | Pass |
| U355-BB-02 | expire_stale_queued_mails() trả count: P2 | mock expire_stale_queued_mails trả 5 | expire_stale_mails_periodic(sender=None) | logger.warning('Expired %d stale queued mails', 5) | Đúng như kết quả mong đợi | Pass |
